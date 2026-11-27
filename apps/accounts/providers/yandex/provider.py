from allauth.socialaccount.providers.yandex.provider import YandexProvider


class CustomYandexProvider(YandexProvider):
    id = "yandex"
    name = "Yandex"

    def get_auth_params(self, request, action):
        params = super().get_auth_params(request, action)
        params["lang"] = "ru"
        return params


provider_classes = [CustomYandexProvider]
