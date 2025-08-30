#!/bin/bash

# Executar testes com cobertura
pytest --cov=app --cov-report=xml --junitxml=test-results.xml tests/

# Executar pylint e gerar relatório
pylint app tests --output-format=parseable > pylint-report.txt || true

# Executar análise do SonarQube
sonar-scanner \
  -Dsonar.host.url=$SONAR_HOST_URL \
  -Dsonar.login=$SONAR_TOKEN \
  -Dsonar.projectKey=ms-cadastro-funcionarios \
  -Dsonar.python.coverage.reportPaths=coverage.xml \
  -Dsonar.python.xunit.reportPath=test-results.xml \
  -Dsonar.python.pylint.reportPath=pylint-report.txt
