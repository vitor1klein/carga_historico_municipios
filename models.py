"""
Database models for the Excel to Database project
"""
from sqlalchemy import Column, String, Text, ForeignKey, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import uuid

Base = declarative_base()

class TbArea(Base):
    """Model for Area data - tb_area table"""
    __tablename__ = 'tb_area'
    
    area_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String(100), nullable=False)
    status = Column(String(50), nullable=False, default='ATIVO')
    dt_criacao = Column(DateTime, nullable=True, default=func.now())
    criado_por = Column(UUID(as_uuid=True), nullable=True)
    dt_atualizacao = Column(DateTime, nullable=True)
    atualizado_por = Column(UUID(as_uuid=True), nullable=True)
    
    # Relationships
    questoes_base = relationship("TbQuestaoBase", back_populates="area")

class TbQuestaoBase(Base):
    """Model for Question data - tb_questao_base table"""
    __tablename__ = 'tb_questao_base'
    
    questao_base_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    area_id = Column(UUID(as_uuid=True), ForeignKey('tb_area.area_id'), nullable=False)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    tipo_base = Column(String(50), nullable=False, default='PADRAO')
    dt_criacao = Column(DateTime, nullable=True, default=func.now())
    criado_por = Column(UUID(as_uuid=True), nullable=True)
    dt_atualizacao = Column(DateTime, nullable=True)
    atualizado_por = Column(UUID(as_uuid=True), nullable=True)
    
    # Relationships
    area = relationship("TbArea", back_populates="questoes_base")
    itens_base = relationship("TbItemBase", back_populates="questao_base")

class TbItemBase(Base):
    """Model for Item data - tb_item_base table"""
    __tablename__ = 'tb_item_base'
    
    item_base_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    questao_base_id = Column(UUID(as_uuid=True), ForeignKey('tb_questao_base.questao_base_id'), nullable=False)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    tipo_base = Column(String(50), nullable=False, default='PADRAO')
    dt_criacao = Column(DateTime, nullable=True, default=func.now())
    criado_por = Column(UUID(as_uuid=True), nullable=True)
    dt_atualizacao = Column(DateTime, nullable=True)
    atualizado_por = Column(UUID(as_uuid=True), nullable=True)
    
    # Relationships
    questao_base = relationship("TbQuestaoBase", back_populates="itens_base")
    acoes_base = relationship("TbAcaoBase", back_populates="item_base")

class TbAcaoBase(Base):
    """Model for Action data - tb_acao_base table"""
    __tablename__ = 'tb_acao_base'
    
    acao_base_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    item_base_id = Column(UUID(as_uuid=True), ForeignKey('tb_item_base.item_base_id'), nullable=False)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    tipo_base = Column(String(50), nullable=False, default='PADRAO')
    dt_criacao = Column(DateTime, nullable=True, default=func.now())
    criado_por = Column(UUID(as_uuid=True), nullable=True)
    dt_atualizacao = Column(DateTime, nullable=True)
    atualizado_por = Column(UUID(as_uuid=True), nullable=True)
    
    # Relationships
    item_base = relationship("TbItemBase", back_populates="acoes_base")

