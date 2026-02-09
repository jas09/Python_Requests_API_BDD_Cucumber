behave -f allure_behave.formatter:AllureFormatter -o allure-results
Copy-Item -Recurse -Force AllureReports\history allure-results\history
allure generate --clean allure-results -o AllureReports
allure open AllureReports
