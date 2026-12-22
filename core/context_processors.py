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
        {
            'name': 'Diabetes Prediction',
            'name_fa': 'تشخیص دیابت',
            'slug': 'diabetes',
            'url_name': 'diabetes:index',
            'icon_key': 'heart',
            'available': True,
        },
        {
            'name': 'Spam Detection',
            'name_fa': 'تشخیص اسپم',
            'slug': 'spam',
            'url_name': 'spam:index',
            'icon_key': 'mail',
            'available': True,
        },
    ]
    return {'PROJECTS': projects, 'CURRENT_YEAR': 2025}