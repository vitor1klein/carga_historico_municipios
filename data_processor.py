"""
Data processing module for handling extracted Excel data
"""
from typing import List, Dict, Any
from database import db_manager
from models import TbArea, TbQuestaoBase, TbItemBase, TbAcaoBase
from sqlalchemy.orm import Session

class DataProcessor:
    """Processes extracted Excel data and saves to database"""
    
    def __init__(self):
        self.db_manager = db_manager
    
    def process_and_save_data(self, extracted_data: List[Dict[str, Any]]) -> bool:
        """Process extracted data and save to database"""
        try:
            session = self.db_manager.get_session()
            
            for record in extracted_data:
                # Process each record
                self._process_record(session, record)
            
            session.commit()
            session.close()
            print(f"Successfully processed and saved {len(extracted_data)} records")
            return True
            
        except Exception as e:
            print(f"Error processing data: {e}")
            if 'session' in locals():
                session.rollback()
                session.close()
            return False
    
    def _process_record(self, session: Session, record: Dict[str, Any]):
        """Process individual record and save to database following hierarchy: area -> question -> item -> action"""
        try:
            # Get or create Area
            area = self._get_or_create_area(session, record.get('area'))
            if not area:
                print(f"Skipping record {record.get('row_index', 'unknown')}: No area specified")
                return
            
            # Get or create Question
            question = self._get_or_create_question(
                session, 
                area.area_id, 
                record.get('question_title'),
                record.get('question_description')
            )
            if not question:
                print(f"Skipping record {record.get('row_index', 'unknown')}: No question specified")
                return
            
            # Get or create Item
            item = self._get_or_create_item(
                session, 
                question.questao_base_id, 
                record.get('item_title'),
                record.get('item_description')
            )
            if not item:
                print(f"Skipping record {record.get('row_index', 'unknown')}: No item specified")
                return
            
            # Get or create Action
            action = self._get_or_create_action(
                session, 
                item.item_base_id, 
                record.get('action_description')
            )
            if not action:
                print(f"Skipping record {record.get('row_index', 'unknown')}: No action specified")
                return
            
        except Exception as e:
            print(f"Error processing record {record.get('row_index', 'unknown')}: {e}")
            raise
    
    def _get_or_create_area(self, session: Session, area_name: str) -> TbArea:
        """Get existing area or create new one"""
        if not area_name:
            return None
            
        area = session.query(TbArea).filter(TbArea.nome == area_name).first()
        if not area:
            area = TbArea(nome=area_name, status='ATIVO')
            session.add(area)
            session.flush()  # Get the ID
        return area
    
    def _get_or_create_question(self, session: Session, area_id: str, question_title: str, question_description: str = None) -> TbQuestaoBase:
        """Get existing question or create new one"""
        if not question_title or not area_id:
            return None
            
        # Try to find existing question by title and area
        question = session.query(TbQuestaoBase).filter(
            TbQuestaoBase.area_id == area_id,
            TbQuestaoBase.titulo == question_title
        ).first()
        
        if not question:
            question = TbQuestaoBase(
                area_id=area_id,
                titulo=question_title,
                descricao=question_description,
                tipo_base='PADRAO'
            )
            session.add(question)
            session.flush()
        return question
    
    def _get_or_create_item(self, session: Session, question_id: str, item_title: str, item_description: str = None) -> TbItemBase:
        """Get existing item or create new one"""
        if not item_title or not question_id:
            return None
            
        # Try to find existing item by title and question
        item = session.query(TbItemBase).filter(
            TbItemBase.questao_base_id == question_id,
            TbItemBase.titulo == item_title
        ).first()
        
        if not item:
            item = TbItemBase(
                questao_base_id=question_id,
                titulo=item_title,
                descricao=item_description,
                tipo_base='PADRAO'
            )
            session.add(item)
            session.flush()
        return item
    
    def _get_or_create_action(self, session: Session, item_id: str, action_description: str) -> TbAcaoBase:
        """Get existing action or create new one"""
        if not action_description or not item_id:
            return None
            
        # Try to find existing action by description and item
        action = session.query(TbAcaoBase).filter(
            TbAcaoBase.item_base_id == item_id,
            TbAcaoBase.descricao == action_description
        ).first()
        
        if not action:
            action = TbAcaoBase(
                item_base_id=item_id,
                titulo=action_description[:200],  # Truncate to fit varchar(200)
                descricao=action_description,
                tipo_base='PADRAO'
            )
            session.add(action)
            session.flush()
        return action
    
    def get_data_summary(self) -> Dict[str, int]:
        """Get summary of data in database"""
        try:
            session = self.db_manager.get_session()
            
            summary = {
                'tb_area': session.query(TbArea).count(),
                'tb_questao_base': session.query(TbQuestaoBase).count(),
                'tb_item_base': session.query(TbItemBase).count(),
                'tb_acao_base': session.query(TbAcaoBase).count()
            }
            
            session.close()
            return summary
            
        except Exception as e:
            print(f"Error getting data summary: {e}")
            return {}

