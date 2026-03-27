import uuid
def new_thread_id(prefix='th'): return f'{prefix}-{uuid.uuid4().hex[:10]}'
