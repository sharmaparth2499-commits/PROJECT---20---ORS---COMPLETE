from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.subject_service import SubjectService
from ..service.course_service import CourseService


class SubjectListCtl(BaseCtl):

    def request_to_form(self, request):
        self.form['name'] = request.POST.get('name', '')
        self.form['description'] = request.POST.get('description', '')
        self.form['course'] = request.POST.get('course', '')

    def display(self, request, id=0):

        if id > 0:
            self.get_service().delete(id)
            return redirect('/ors/SubjectList/')

        self.form['list'] = self.get_service().search(self.form)
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request):

        if request.POST.get('operation', '') == "next":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] += 1

        if request.POST.get('operation', '') == "previous":
            self.form['page_no'] = int(request.POST.get('pageNo', 1))
            self.form['page_no'] -= 1

        if request.POST.get('operation', '') == "search":
            self.form['page_no'] = 1
            self.request_to_form(request)

        self.form['list'] = self.get_service().search(self.form)

        return render(request, self.get_template(), {'form': self.form})

    def get_service(self):
        return SubjectService()

    def get_template(self):
        return 'subject_list.html'