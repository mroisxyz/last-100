import os

LINE = "$20 on a haircut, $40 on a bus ticket, and $40 on groceries, because the haircut and the ticket get me to the interview and the groceries keep me fed until the answer comes."

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(LINE)
