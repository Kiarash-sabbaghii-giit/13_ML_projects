def projects_list(request):
    projects = [
        {
            'name': 'Iris Classification',
            'name_fa': 'گل زنبق',
            'slug': 'iris',
            'url_name': 'iris:index',
            'icon_key': 'flower',
            'available': True,
        },
        # {'name': 'Titanic Survival', 'slug': 'titanic',
        #  'url_name': 'titanic:index', 'icon_key': 'ship', 'available': False},
    ]
    return {'PROJECTS': projects, 'CURRENT_YEAR': 2025}