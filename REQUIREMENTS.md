# Карта соответствия обязательным требованиям

| № | Требование | Где показать в коде / интерфейсе |
|---|---|---|
| 1 | Django-проект с правильной структурой | `manage.py`, `config/settings.py`, приложения `accounts/`, `catalog/`, `orders/` |
| 2 | Минимум 4 модели БД | `catalog/models.py`: `Restaurant`, `Category`, `Product`; `orders/models.py`: `Order`, `OrderItem` (всего 5 собственных моделей) |
| 3 | ForeignKey и ManyToMany | `Product.restaurant`, `Product.category`, `Order.customer`, `OrderItem.order`, `OrderItem.product`; `Order.products` с `through='OrderItem'` |
| 4 | CRUD основных сущностей | `catalog/admin.py`, `orders/admin.py`; Django Admin предоставляет создание, просмотр, изменение и удаление зарегистрированных сущностей |
| 5 | HTML-шаблоны с наследованием | `templates/base.html`; дочерние страницы используют `{% extends 'base.html' %}` |
| 6 | Формы и валидация | `accounts/forms.py:RegisterForm`, `catalog/forms.py` (ModelForm), `orders/forms.py:CheckoutForm`; проверки email, цены и адреса |
| 7 | Административная панель | `config/urls.py` (`/admin/`), `catalog/admin.py`, `orders/admin.py`; позиции заказа отображаются inline |
| 8 | Регистрация и авторизация | `accounts/views.py`, `accounts/forms.py`, `accounts/urls.py`; Django `LoginView` и `LogoutView` |
| 9 | Разграничение доступа | `login_required` на оформлении и истории; история фильтруется по `request.user`; каталог открыт гостям; CRUD доступен staff через Admin |
| 10 | Основной бизнес-процесс | `orders/views.py:checkout`: проверка корзины, расчёт суммы и доставки, атомарное создание заказа и позиций, очистка корзины |
| 11 | Поиск и фильтрация | `catalog/views.py:home` и `restaurant_detail`: поиск по тексту и фильтры по кухне/категории |
| 12 | Работоспособность | `accounts/tests/`, `catalog/tests/`, `orders/tests/`; команды проверки и запуска приведены в README |

## Как показать преподавателю

1. Запустить сайт и открыть каталог без авторизации.
2. Зарегистрировать пользователя и войти.
3. Найти ресторан через поиск и выбрать кухню; открыть меню и применить поиск/категорию.
4. Добавить блюда в корзину, изменить количество и перейти к оформлению.
5. Оформить заказ и открыть «Мои заказы».
6. Войти в `/admin/` под superuser, создать/изменить/удалить ресторан, категорию или блюдо; открыть заказ и показать inline-позиции.
7. Запустить тесты командой `python manage.py test`.

В проекте пять собственных моделей предметной области. Это превышает минимальное требование «не менее четырёх».
