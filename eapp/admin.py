from flask_admin.contrib.sqla import ModelView

from eapp.models import Category, Product, UserRoleEnum
from flask_admin import Admin, BaseView, expose, AdminIndexView
from eapp import app, db, dao
from flask_login import logout_user, current_user
from flask import redirect

class MyAdminIndexView(AdminIndexView):
    @expose('/')
    def index(self):
        return self.render('admin/index.html', stats=dao.count_products_by_cate())

admin = Admin(app=app, name="EpPiTi Admin", index_view=MyAdminIndexView())

class AdminModelView(ModelView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated and current_user.user_role == UserRoleEnum.ADMIN

class AuthenticatedBaseView(BaseView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated

class ProductView(AdminModelView):
    column_list = ['id', 'name', 'price', 'active', 'category_id']
    column_searchable_list = ['name', 'price']
    can_export = True
    edit_modal = True
    column_editable_list = ['name']
    page_size = 10



class StatsView(AuthenticatedBaseView):
    @expose('/')
    def __index__(self):
        return self.render('admin/stats.html')

class LogoutView(AuthenticatedBaseView):
    @expose('/')
    def __index__(self):
        logout_user()
        return redirect('/admin')


admin.add_view(AdminModelView(Category, db.session))
admin.add_view(ProductView(Product, db.session))
admin.add_view(StatsView(name='Thống kê - Báo cáo'))
admin.add_view(LogoutView(name='Đăng xuất'))