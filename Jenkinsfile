pipeline {
    agenty any

    stages {
        stage('Clone Repo') {
            steps {
            git 'https://github.com/ziazeshan141/two-tier-app.git'
        }
    }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t two-tier-app .'
        }
    }

        stage('Deploy') {
            steps {
                sh 'docker-compose down'
                sh 'docker-compose up -d'
            }
        }
    }
}    