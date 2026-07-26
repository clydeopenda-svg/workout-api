clyde@clyde-HP-EliteBook-840-G3:~/development/module_five/labs/workout-api$ cat > .gitignore << 'EOF'
__pycache__/
*.pyc
*.db
instance/
.env
EOFea/e/
clyde@clyde-HP-EliteBook-840-G3:~/development/module_five/labs/workout-api$ ls -la
total 112
drwxrwxr-x 4 clyde clyde  4096 Jul 26 22:00 .
drwxrwxr-x 6 clyde clyde  4096 Jul 25 18:45 ..
-rw-r--r-- 1 clyde clyde 28672 Jul 26 19:35 app.db
-rw-rw-r-- 1 clyde clyde  5151 Jul 26 18:23 app.py
-rw-rw-r-- 1 clyde clyde   274 Jul 26 18:23 config.py
drwxrwxr-x 7 clyde clyde  4096 Jul 26 22:01 .git
-rw-rw-r-- 1 clyde clyde    55 Jul 26 22:03 .gitignore
drwxrwxr-x 3 clyde clyde  4096 Jul 26 18:59 migrations
-rw-rw-r-- 1 clyde clyde  3569 Jul 26 18:23 models.py
-rw-rw-r-- 1 clyde clyde   393 Jul 25 18:45 Pipfile
-rw-r--r-- 1 clyde clyde 36067 Jul 25 18:48 Pipfile.lock
-rw-rw-r-- 1 clyde clyde     0 Jul 25 18:56 README.md
-rw-rw-r-- 1 clyde clyde  1457 Jul 26 18:24 schemas.py
-rw-rw-r-- 1 clyde clyde  2089 Jul 26 18:24 seed.py
clyde@clyde-HP-EliteBook-840-G3:~/development/module_five/labs/workout-api$ 