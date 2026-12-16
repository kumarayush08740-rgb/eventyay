from eventyay.common.social_links import infer_social_network, parse_social_links_from_csv


def test_infer_social_network_supports_http_and_www():
    assert infer_social_network('http://github.com/octocat') == 'github'
    assert infer_social_network('https://www.youtube.com/@mychannel') == 'youtube'
    assert infer_social_network('http://www.github.com/octocat') == 'github'
    assert infer_social_network('https://example.com') == 'website'
    assert infer_social_network('http:github.com/octocat') is None


def test_parse_social_links_from_csv_preserves_http_and_www_networks():
    assert parse_social_links_from_csv('http://github.com/octocat; https://www.youtube.com/@mychannel') == [
        ('github', 'http://github.com/octocat'),
        ('youtube', 'https://www.youtube.com/@mychannel'),
    ]
