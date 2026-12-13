from urllib.parse import urlencode

from django.http import HttpResponseNotAllowed
from django.shortcuts import redirect, render
from django.urls import reverse

from .api import APIError, dog_breeds, dog_image, pokemon


def home(request):
    template = 'practice/home.html'
    return render(request, template)


def dogs(request):
    template = 'practice/dogs.html'
    context = {'breeds': [], 'photos': [], 'entered': ''}
    try:
        context['breeds'] = dog_breeds()
        if request.method == 'POST':
            context['entered'] = request.POST.get('breeds', '')
            requested = list(
                dict.fromkeys(
                    value.strip().lower()
                    for value in context['entered'].split(',')
                    if value.strip()
                )
            )
            known = set(context['breeds'])
            for breed in requested[:10]:
                if breed in known:
                    context['photos'].append(
                        {'breed': breed, 'url': dog_image(breed)}
                    )
                else:
                    context.setdefault('errors', []).append(
                        f'Неизвестная порода: {breed}'
                    )
            if len(requested) > 10:
                context.setdefault('errors', []).append(
                    'Показаны только первые 10 пород'
                )
    except APIError as error:
        context.setdefault('errors', []).append(str(error))
    return render(request, template, context)


def team(request):
    members = request.session.get('team', [])
    template = 'practice/team.html'
    context = {
        'members': members,
        'message': request.GET.get('message', ''),
        'error': request.GET.get('error', ''),
    }
    return render(request, template, context)


def team_redirect(key, text):
    return redirect(reverse('practice:team') + '?' + urlencode({key: text}))


def add_pokemon(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    name = request.POST.get('name', '').strip().lower()
    if not name:
        return team_redirect('error', 'Введите имя покемона')
    members = request.session.get('team', [])
    if any(member['name'] == name for member in members):
        return team_redirect('error', 'Этот покемон уже в команде')
    try:
        chosen = pokemon(name)
    except APIError as error:
        return team_redirect('error', str(error))
    if any(member['name'] == chosen['name'] for member in members):
        return team_redirect('error', 'Этот покемон уже в команде')
    request.session['team'] = members + [chosen]
    return team_redirect('message', f'{chosen["name"]} добавлен в команду')


def remove_pokemon(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    name = request.POST.get('name', '')
    members = request.session.get('team', [])
    request.session['team'] = [
        member for member in members if member['name'] != name
    ]
    return team_redirect('message', f'{name} удалён из команды')


def search_pokemon(request):
    template = 'practice/search.html'
    name = request.GET.get('name', '').strip().lower()
    context = {'query': name}
    if name:
        try:
            context['found'] = pokemon(name)
        except APIError as error:
            context['error'] = str(error)
    else:
        context['error'] = 'Введите имя покемона'
    return render(request, template, context)


def simulate_battle(first, second):
    hp = [max(1, first['hp']), max(1, second['hp'])]
    fighters = [first, second]
    turn = 0 if first['speed'] >= second['speed'] else 1
    log = []
    for _ in range(200):
        defender = 1 - turn
        damage = max(
            1,
            round(
                fighters[turn]['attack']
                * 12
                / (fighters[defender]['defense'] + 12)
            ),
        )
        hp[defender] = max(0, hp[defender] - damage)
        log.append(
            f'{fighters[turn]["name"]} наносит {damage} урона; '
            f'у {fighters[defender]["name"]} осталось {hp[defender]} HP'
        )
        if hp[defender] == 0:
            return fighters[turn]['name'], log
        turn = defender
    return 'Ничья', log


def battle(request):
    template = 'practice/battle.html'
    members = request.session.get('team', [])
    context = {'members': members}
    if request.method == 'POST':
        first = request.POST.get('first')
        second = request.POST.get('second')
        team = {member['name']: member for member in members}
        if first == second or first not in team or second not in team:
            context['error'] = 'Выберите двух разных покемонов из команды'
        else:
            winner, log = simulate_battle(team[first], team[second])
            context.update(first=first, second=second, winner=winner, log=log)
    return render(request, template, context)
