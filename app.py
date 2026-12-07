from flask import Flask
from controllers import bp
from models import init_db
import os

def create_app(config=None):
    app = Flask(__name__)
    app.config.update(DATABASE=os.environ.get('DATABASE_PATH', os.path.join(app.instance_path,'estoque.db')))
    if config: app.config.update(config)
    init_db(app.config['DATABASE'])
    app.register_blueprint(bp)
    return app

if __name__ == '__main__':
    create_app().run()
