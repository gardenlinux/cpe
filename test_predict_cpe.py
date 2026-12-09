import os
from pathlib import Path
import runpy
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch


SCRIPT = str(Path(__file__).with_name("predict-cpe.py"))


class PredictCPETest(unittest.TestCase):
    def run_script(self, env, releases):
        repo = Mock()
        repo.get_releases.return_value = releases
        arguments = {
            '<RELEASE>': '2150.17.2',
            '--repo': 'gardenlinux/gardenlinux-sci',
            '--cpe-edition': 'sci',
        }
        with (
            patch.dict(os.environ, env, clear=True),
            patch('docopt.docopt', return_value=arguments),
            patch('github.Github') as github,
            patch('nvdlib.searchCPE', side_effect=RuntimeError('NVD reached')) as nvd,
        ):
            github.return_value.get_repo.return_value = repo
            with self.assertRaises((SystemExit, RuntimeError)) as error:
                runpy.run_path(SCRIPT, run_name='__main__')
            return github, nvd, error.exception

    def test_matches_tag_not_display_name(self):
        module = runpy.run_path(SCRIPT)
        release = SimpleNamespace(tag_name='2150.17.2', name='SCI release')
        repo = Mock()
        repo.get_releases.return_value = [release]
        self.assertIs(module['get_gh_release'](repo, '2150.17.2'), release)
        self.assertIsNone(module['get_gh_release'](repo, 'SCI release'))

    def test_missing_release_fails_before_nvd(self):
        _, nvd, error = self.run_script({}, [])
        self.assertIsInstance(error, SystemExit)
        self.assertIn('2150.17.2', str(error))
        self.assertIn('GH_TOKEN', str(error))
        nvd.assert_not_called()

    def test_published_release_can_use_anonymous_access(self):
        release = SimpleNamespace(tag_name='2150.17.2')
        github, nvd, _ = self.run_script({}, [release])
        github.assert_called_once_with()
        nvd.assert_called_once()

    def test_token_support_and_precedence(self):
        for env, expected in [
            ({'GH_TOKEN': 'gh-token'}, 'gh-token'),
            ({'GITHUB_TOKEN': 'github-token'}, 'github-token'),
            ({'GH_TOKEN': 'gh-token', 'GITHUB_TOKEN': 'github-token'}, 'gh-token'),
        ]:
            with self.subTest(env=env):
                release = SimpleNamespace(tag_name='2150.17.2', draft=True)
                github, nvd, _ = self.run_script(env, [release])
                self.assertEqual(github.call_args.kwargs['auth'].token, expected)
                nvd.assert_called_once()


if __name__ == '__main__':
    unittest.main()
