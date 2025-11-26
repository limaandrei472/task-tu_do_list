from django.db import models
from django.conf import settings

class Task(models.Model):

    # Correção 1: Para opções fixas, usamos TextChoices, não models.Model
    class Priority(models.TextChoices):
        BAIXA = 'B', 'Baixa'
        MEDIA = 'M', 'Média'
        ALTA = 'A', 'Alta'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks', # Sugestão: plural é melhor para acessar (user.tasks.all())
        null=True,
        blank=True
    )

    titulo = models.CharField('Título', max_length=256)
    descricao = models.TextField('Descrição', null=True, blank=True)
    concluida = models.BooleanField('Concluída', default=False)
    
    prioridade = models.CharField(
        'Prioridade',
        max_length=1,
        choices=Priority.choices,
        default=Priority.MEDIA
    ) # Faltava uma vírgula aqui no seu código original

    data_limite = models.DateField('Data limite', null=True, blank=True)
    
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    # Correção 2: O segundo campo não pode ter o mesmo nome 'criado_em'
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        # Correção 3: 'criado em' tinha um espaço, deve ser 'criado_em' (nome da variável)
        ordering = ['concluida', 'data_limite', '-prioridade', '-criado_em']

    # É importante adicionar o __str__ para o objeto aparecer com o nome certo no Admin
    def __str__(self):
        return self.titulo