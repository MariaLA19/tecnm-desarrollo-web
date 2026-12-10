"""cambiar tableros a usuario_id

Revision ID: ac8c173e2588
Revises: be5d776a3979
Create Date: 2026-12-09 19:31:31.300032

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'ac8c173e2588'
down_revision: Union[str, Sequence[str], None] = 'be5d776a3979'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('tableros', sa.Column('usuario_id', sa.Integer(), nullable=True))
    op.add_column('tableros', sa.Column('total_tareas', sa.Integer(), nullable=True))

    with op.batch_alter_table('tableros', recreate='always') as batch_op:
        batch_op.create_foreign_key('fk_tableros_usuario_id', 'usuarios', ['usuario_id'], ['id'])
        batch_op.drop_column('owner')
        batch_op.drop_column('descripcion')

    with op.batch_alter_table('tareas', recreate='always') as batch_op:
        batch_op.alter_column('fecha_limite', existing_type=sa.VARCHAR(), type_=sa.Date(), existing_nullable=True)
        batch_op.drop_column('owner')

def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('tareas', recreate='always') as batch_op:
        batch_op.add_column(sa.Column('owner', sa.VARCHAR(), nullable=False))
        batch_op.alter_column('fecha_limite', existing_type=sa.Date(), type_=sa.VARCHAR(), existing_nullable=True)

    with op.batch_alter_table('tableros', recreate='always') as batch_op:
        batch_op.add_column(sa.Column('descripcion', sa.VARCHAR(), nullable=True))
        batch_op.add_column(sa.Column('owner', sa.VARCHAR(), nullable=False))
        batch_op.drop_column('total_tareas')
        batch_op.drop_column('usuario_id')