"""도식 다시 만들기: python3 _src/diagrams/build.py [그림이름 …]   (이름 없으면 전부)

그림이름: security · business · h2scope
"""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FIGS = ["business"]   # security·h2scope는 2026.12.30 그림(explain_figs.py의 gate·h2)으로 바꿔 뺐다

if __name__ == "__main__":
    for name in (sys.argv[1:] or FIGS):
        importlib.import_module(f"fig_{name}").build(ROOT)
        print("ok", name)
