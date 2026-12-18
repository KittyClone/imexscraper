import unittest

from imexscraper.scraper import get_direct_image_url


class FakeResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        pass


class FakeSession:
    def __init__(self, get_response, post_response):
        self.get_response = get_response
        self.post_response = post_response
        self.post_args = None

    def get(self, url):
        return self.get_response

    def post(self, url, **kwargs):
        self.post_args = (url, kwargs)
        return self.post_response


class GetDirectImageUrlTests(unittest.TestCase):
    def test_submits_continue_button_with_hidden_form_fields(self):
        viewer_url = 'https://imx.to/i/example'
        session = FakeSession(
            FakeResponse(
                '<form method="POST"><input type="hidden" name="imgToken" value="token">'
                '<button type="submit" name="imgContinue" value="Continue">Continue</button>'
                '</form>'
            ),
            FakeResponse('<img src="https://image.imx.to/example.jpg">'),
        )

        image_url = get_direct_image_url(viewer_url, session, verbose=False)

        self.assertEqual(image_url, 'https://image.imx.to/example.jpg')
        self.assertEqual(
            session.post_args,
            (
                viewer_url,
                {
                    'data': {'imgToken': 'token', 'imgContinue': 'Continue'},
                    'headers': {'Referer': viewer_url},
                },
            ),
        )


if __name__ == '__main__':
    unittest.main()
