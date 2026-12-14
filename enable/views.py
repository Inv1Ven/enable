from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from taggit.models import Tag

from .models import Member, Concert, Comment
from .forms import CommentForm


class HomeView(TemplateView):
    template_name = 'enable/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['members'] = Member.published.all()[:3]
        context['concerts'] = Concert.objects.all()[:3]
        return context


class MemberListView(ListView):
    model = Member
    context_object_name = 'members'
    template_name = 'enable/member_list.html'
    paginate_by = 6

    def get_queryset(self):
        queryset = Member.published.all()
        tag_slug = self.kwargs.get('tag_slug')
        self.tag = None
        if tag_slug:
            self.tag = get_object_or_404(Tag, name__iexact=tag_slug)
            queryset = queryset.filter(tags__in=[self.tag])
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag'] = self.tag
        return context


def member_detail(request, year, month, day, slug):
    member = get_object_or_404(
        Member.published,
        slug=slug,
        publish__year=year,
        publish__month=month,
        publish__day=day
    )
    comments = member.comments.filter(active=True)
    new_comment = None
    comment_form = CommentForm()

    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.member = member
            new_comment.save()
            comment_form = CommentForm()

    return render(request, 'enable/member_detail.html', {
        'member': member,
        'comments': comments,
        'new_comment': new_comment,
        'comment_form': comment_form,
    })


class ConcertListView(ListView):
    model = Concert
    context_object_name = 'concerts'
    template_name = 'enable/concert_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = Comment.objects.filter(active=True).order_by('-created')[:10]
        return context

    def post(self, request, *args, **kwargs):
        form = CommentForm(data=request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.member = Member.published.first()
            comment.save()
            return redirect('enable:concert_list')
        return self.get(request, *args, **kwargs)

@require_POST
def like_member(request, pk):
    member = get_object_or_404(Member, id=pk)
    member.likes += 1
    member.save(update_fields=['likes'])
    return JsonResponse({'likes': member.likes})
