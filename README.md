# Практична робота №7 — Статичний аналіз коду за допомогою SonarQube

**Варіант 1. Калькулятор кредиту** (Python)
Виконав: Кульомін Нікіта, група З-41

Програма рахує щомісячний ануїтетний платіж, переплату, графік погашення
(виводить і зберігає у `schedule.csv`) та попереднє рішення банку.

## Структура
- `src/loan_calculator.py` — код програми
- `sonar-project.properties` — налаштування аналізу SonarQube

## Історія
- тег `before` — версія з навмисними проблемами (невикористані змінні,
  дубльований розрахунок, функція з високою складністю, баги)
- гілка `main` — виправлена версія

## Запуск програми
```
python src/loan_calculator.py
```

## Запуск аналізу
1. Запустити SonarQube:
   ```
   docker run -d --name sonarqube -p 9000:9000 sonarqube:community
   ```
2. Відкрити http://localhost:9000 (admin / admin), створити токен:
   My Account → Security → Generate Token.
3. У корені проєкту запустити сканер (Docker-образ, Windows PowerShell):
   ```
   docker run --rm -e SONAR_HOST_URL="http://host.docker.internal:9000" -e SONAR_TOKEN="ВАШ_ТОКЕН" -v "${PWD}:/usr/src" sonarsource/sonar-scanner-cli
   ```
   або встановленим sonar-scanner:
   ```
   sonar-scanner -Dsonar.host.url=http://localhost:9000 -Dsonar.token=ВАШ_ТОКЕН
   ```
4. Для аналізу версії «до»: `git checkout before`, для версії «після»: `git checkout main`.
