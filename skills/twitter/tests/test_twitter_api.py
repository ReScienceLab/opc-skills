"""Offline transport and compatibility tests for the Twitter skill."""
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from twitter_api import api_get


@patch.dict(os.environ, {"TWITTERAPI_API_KEY": "old", "BLIPBIRD_API_KEY": "new"}, clear=True)
@patch("urllib.request.urlopen")
class TwitterAPITest(unittest.TestCase):
    def test_legacy_host_and_key_are_paired(self, send):
        send.return_value = io.BytesIO(b'{"tweets":[]}')
        api_get("tweets", {"tweet_ids": "12"})
        req = send.call_args.args[0]
        self.assertEqual(req.host, "api.twitterapi.io")
        self.assertEqual(req.get_header("X-api-key"), "old")

    def test_search_is_opt_in(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        send.return_value = io.BytesIO(b'{"tweets":[{"id":"1"}]}')
        result = api_get("tweet/advanced_search", {"query": "a & b", "cursor": None})
        req = send.call_args.args[0]
        self.assertEqual(req.full_url, "https://api.blipbird.com/twitter/tweet/advanced_search?query=a+%26+b")
        self.assertEqual(req.get_header("X-api-key"), "new")
        self.assertEqual(result["tweets"][0]["id"], "1")

    def test_incompatible_calls_and_missing_key_do_not_fall_back(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        with redirect_stderr(io.StringIO()):
            for path in ("space", "user_about", "community/get_tweets_from_all_community"):
                with self.subTest(path=path), self.assertRaises(SystemExit):
                    api_get(path)
            del os.environ["BLIPBIRD_API_KEY"]
            with self.assertRaises(SystemExit):
                api_get("user/info")
            os.environ["TWITTER_PROVIDER"] = "typo"
            with self.assertRaises(SystemExit):
                api_get("user/info")
        send.assert_not_called()

    def test_timeline_preserves_outer_cursor(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        page = {"data": {"tweets": [{"id": "2"}]}, "has_next_page": True, "next_cursor": "abc"}
        send.return_value = io.BytesIO(json.dumps(page).encode())
        data = api_get("user/last_tweets", {"userName": "studio"})
        self.assertEqual(data["tweets"], page["data"]["tweets"])
        self.assertEqual(data["next_cursor"], "abc")

    def test_community_path_and_id(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        send.return_value = io.BytesIO(b'{"community_info":{"name":"Music"}}')
        result = api_get("community", {"communityId": "32"})
        self.assertEqual(send.call_args.args[0].selector, "/twitter/community/info?community_id=32")
        self.assertEqual(result["data"]["name"], "Music")

    def test_provider_error_is_not_an_empty_timeline(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        send.return_value = io.BytesIO(b'{"status":"error","msg":"missing user","data":{"tweets":[]}}')
        with self.assertRaisesRegex(SystemExit, "missing user"):
            api_get("user/last_tweets", {"userName": "studio"})

    def test_moderators_and_article_envelopes(self, send):
        os.environ["TWITTER_PROVIDER"] = "blipbird"
        send.side_effect = [
            io.BytesIO(b'{"members":[{"id":"1"}]}'),
            io.BytesIO(b'{"article":{"contents":[{"text":"First"},{"text":"Second"}]}}'),
        ]
        self.assertEqual(api_get("community/moderators")["moderators"], [{"id": "1"}])
        self.assertEqual(api_get("article")["data"]["content"], "First\nSecond")

    def test_discontinued_service_does_not_forward_credentials(self, send):
        send.side_effect = HTTPError("https://api.twitterapi.io", 410, "Gone", {}, io.BytesIO(b"gone"))
        with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
            api_get("user/info")
        self.assertIn("410", err.getvalue())
        send.assert_called_once()
