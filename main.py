# while True:
#     try:
#         user = int(input('Введите команду: \n1-парсинг с сайта \n2-обработка и вывод данных \nКоманда-'))
#         if user == 1:
#             from parser import setup_selenium, get_data_from_site
#
#             driver = setup_selenium()
#             print('Подготавливаюсь...')
#             soup = get_data_from_site(driver)
#             print('Открываю сайт и собираю информацию...')
#             soup = soup.prettify()
#
#             with open('data.txt', 'w', encoding='UTF-8') as file:
#                 file.write(soup)
#             print('Переписываю информацию в файл...')
#             driver.quit()
#             print('Закрыл браузер')
#
#         elif user == 2:
#             from handler import read_data, formatter_for_data, create_results
#
#             data = read_data()
#             content = formatter_for_data(data)
#             create_results(content)
#
#     except ValueError:
#         print('Введите цифру -_-')
#     except Exception as exc:
#         print(exc)


from parser import setup_selenium, get_data_from_site
from handler import read_data, formatter_for_data, create_results

driver = setup_selenium()
print('Подготавливаюсь...')
soup = get_data_from_site(driver)
print('Открываю сайт и собираю информацию...')
soup = soup.prettify()

with open('data.txt', 'w', encoding='UTF-8') as file:
    file.write(soup)
print('Переписываю информацию в файл...')
driver.quit()
print('Закрыл браузер...')


data = read_data()
print('Прочитал информацию...')
content = formatter_for_data(data)
print('Обрабатываю...')
create_results(content)
print('Создал result.xlsx')