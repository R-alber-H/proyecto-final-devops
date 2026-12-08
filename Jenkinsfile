pipeline {
    agent any
    stages {
        stage('Verificar archivos y Python') {
            steps {
                sh 'ls -la'
                sh 'python3 -m py_compile api_cisco.py webex_notifier.py main.py'
            }
        }
        stage('Construir imagen Docker') {
            steps {
                sh 'docker build -t cisco-catalyst-app .'
            }
        }
    }
}