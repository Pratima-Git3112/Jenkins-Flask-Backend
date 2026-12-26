pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Validate Application') {
            steps {
                sh '.venv/bin/python -m py_compile app.py'
            }
        }

        stage('Deploy Flask Backend') {
            steps {
                sh '''
                    sudo mkdir -p /opt/flask-app
                    sudo cp app.py requirements.txt /opt/flask-app/
                    sudo python3 -m venv /opt/flask-app/venv
                    sudo /opt/flask-app/venv/bin/pip install -r /opt/flask-app/requirements.txt
                    sudo systemctl restart flask-app
                '''
            }
        }
    }
}
