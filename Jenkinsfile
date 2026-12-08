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
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pytest test_app.py -v
                '''
            }
        }

        stage('Build Verification') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m py_compile app.py
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask application pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed!'
        }
    }
}
