import subprocess

def run_migration():
    subprocess.run('poetry env activate', shell=True)
    subprocess.run('poetry run alembic upgrade head', shell=True)
    print("ALEMBIC: Database migrations complete")