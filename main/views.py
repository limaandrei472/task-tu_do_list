from django.shortcuts import render
from main.models import Task
from django.shortcuts import render, redirect, get_object_or_404

def task_list(request):

    tarefas = Task.objects.all()
    context = {
        'tarefas':tarefas
    }

    return render(request,'tasks/task_list.html', context)

def task_ok(request):

    tarefas = Task.objects.filter(concluida=1)
    context = {
        'tarefas':tarefas
    }
    return render(request,'tasks/task_list.html', context)

def task_nok(request):

    tarefas = Task.objects.filter(concluida=0)
    context = {
        'tarefas':tarefas
    }
    return render(request,'tasks/task_list.html', context)


# CUIDADO AQUI: Verifique se o nome do seu model no arquivo models.py é "Task" ou "Tarefa"
# Se for "Tarefa", mude para: from .models import Tarefa
from .models import Task 

# --- Mantenha sua view task_list aqui ---
def task_list(request):
    tarefas = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tarefas': tarefas})

# --- Adicione estas novas funções ABAIXO da task_list ---

def task_update(request, pk):
    # 1. Pega a tarefa pelo ID (pk) ou dá erro se não achar
    task = get_object_or_404(Task, pk=pk)

    # 2. Se o usuário clicou em "Salvar" (Método POST)
    if request.method == 'POST':
        task.titulo = request.POST.get('titulo')
        task.descricao = request.POST.get('descricao')
        
        # Checkbox: se não vier no POST, é porque foi desmarcado (False)
        if 'concluida' in request.POST:
            task.concluida = True
        else:
            task.concluida = False

        # Data: só salva se não estiver vazio
        data = request.POST.get('data_limite')
        if data: 
            task.data_limite = data
            
        task.save() # Salva no banco de dados
        return redirect('task_list') # Volta para a lista

    # 3. Se for apenas abrir a página (Método GET)
    return render(request, 'tasks/task_form.html', {'task': task})

def task_delete(request, pk):
    # 1. Busca a tarefa
    task = get_object_or_404(Task, pk=pk)
    
    # 2. Deleta
    task.delete()
    
    # 3. Volta para a lista
    return redirect('task_list')

def task_create(request):
    # Se o usuário clicou no botão "Salvar" (POST)
    if request.method == 'POST':
        task = Task() # Cria uma tarefa novinha em folha
        
        # Pega os dados do HTML e coloca na tarefa
        task.titulo = request.POST.get('titulo')
        task.descricao = request.POST.get('descricao')
        
        if 'concluida' in request.POST:
            task.concluida = True
        else:
            task.concluida = False

        data = request.POST.get('data_limite')
        if data: 
            task.data_limite = data
            
        task.save() # Salva no banco
        return redirect('task_list') # Volta pra lista

    # Se apenas abriu a página, mostra o formulário vazio
    return render(request, 'tasks/task_form.html')