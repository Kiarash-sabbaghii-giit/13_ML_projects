def projects_list(request):
    projects = [
        {'name': 'Iris Classification', 'name_fa': 'گل زنبق', 'slug': 'iris', 'url_name': 'iris:index', 'icon_key': 'flower', 'available': True},
        {'name': 'Diabetes Prediction', 'name_fa': 'تشخیص دیابت', 'slug': 'diabetes', 'url_name': 'diabetes:index', 'icon_key': 'heart', 'available': True},
        {'name': 'Spam Detection', 'name_fa': 'تشخیص اسپم', 'slug': 'spam', 'url_name': 'spam:index', 'icon_key': 'mail', 'available': True},
        {'name': 'Persian Sentiment', 'name_fa': 'تحلیل احساسات فارسی', 'slug': 'sentiment', 'url_name': 'sentiment:index', 'icon_key': 'smile', 'available': True},
        {'name': 'Breast Cancer', 'name_fa': 'تشخیص سرطان سینه', 'slug': 'cancer', 'url_name': 'cancer:index', 'icon_key': 'shield', 'available': True},
        {'name': 'Wine Classification', 'name_fa': 'تشخیص کیفیت شراب', 'slug': 'wine', 'url_name': 'wine:index', 'icon_key': 'wine', 'available': True},
        {
            'name': 'Heart Disease',
            'name_fa': 'تشخیص بیماری قلبی',
            'slug': 'heart',
            'url_name': 'heart:index',
            'icon_key': 'activity',
            'available': True,
        },
        {
            'name': 'Mobile Price',
            'name_fa': 'پیش‌بینی قیمت گوشی',
            'slug': 'phone',
            'url_name': 'phone:index',
            'icon_key': 'phone',
            'available': True,
        },
        {
            'name': 'Churn Prediction',
            'name_fa': 'پیش‌بینی ترک مشتری',
            'slug': 'churn',
            'url_name': 'churn:index',
            'icon_key': 'user-x',
            'available': True,
        },
        {
            'name': 'Social Ads',
            'name_fa': 'تبلیغات شبکه اجتماعی',
            'slug': 'social_ads',
            'url_name': 'social_ads:index',
            'icon_key': 'users',
            'available': True,
        },
    ]
    return {'PROJECTS': projects, 'CURRENT_YEAR': 2025}