import os
root = r'C:\Users\admin\Desktop\ecommerce-chatbot\.venv\Lib\site-packages'
for dirpath, dirnames, filenames in os.walk(root):
    for fn in filenames:
        if fn.endswith('.py'):
            path = os.path.join(dirpath, fn)
            try:
                with open(path, 'r', errors='ignore') as f:
                    s = f.read()
            except Exception:
                continue
            if 'ConversationalRetrievalChain' in s:
                print(path)
