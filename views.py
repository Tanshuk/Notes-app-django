from django.shortcuts import render, redirect
from .models import Note


def home(request):

    if request.method == "POST":
        content = request.POST.get("content")

        if content.strip():
            Note.objects.create(content=content)

        return redirect('/')

    notes = Note.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'notes': notes
    })


def delete_note(request, id):
    note = Note.objects.get(id=id)
    note.delete()

    return redirect('/')