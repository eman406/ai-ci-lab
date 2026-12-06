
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
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('AI Risk Prediction') {
            environment {
                BASE_REF = 'origin/main'
            }
            steps {
                sh '''
                    git fetch origin main
                    . .venv/bin/activate
                    python ml/generate_history.py
                    python ml/train.py
                    python ml/predict_risk.py
                    python ml/flaky.py
                '''
            }
        }

        stage('Lint and Tests') {
            parallel {
                stage('Lint') {
                    steps {
                        sh '''
                            . .venv/bin/activate
                            flake8 app tests --max-line-length 100
                        '''
                    }
                }

                stage('Tests') {
                    steps {
                        script {
                            def risk = readFile('risk_level.txt').trim()

                            if (risk == 'LOW') {
                                sh '''
                                    . .venv/bin/activate
                                    python -m pytest tests -m core -v
                                '''
                            } else {
                                sh '''
                                    . .venv/bin/activate
                                    python -m pytest tests -v
                                '''
                            }
                        }
                    }
                }
            }
        }

        stage('Performance Gate') {
            when {
                expression { return env.CHANGE_ID != null }
            }
            steps {
                sh '''
                    . .venv/bin/activate
                    git checkout origin/main -- app
                    python -m perf.measure perf/baseline.json
                    git checkout HEAD -- app
                    python -m perf.measure perf/current.json
                    python perf/perf_gate.py
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'risk_comment.md,risk_level.txt,quarantine.txt,perf/*.json',
                             allowEmptyArchive: true
        }
        failure {
            script {
                if (fileExists('risk_comment.md')) {
                    echo readFile('risk_comment.md')
                }
                if (fileExists('quarantine.txt')) {
                    echo 'Quarantined tests:'
                    echo readFile('quarantine.txt')
                }
            }
        }
    }
}
