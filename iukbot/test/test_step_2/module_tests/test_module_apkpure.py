from pathlib import Path
from .base import ModuleTestBase, tempapkfile
from iukbot.test.iukbot_fixtures import iukbot_test_dir


class TestAPKPure(ModuleTestBase):
    modules_overrides = ["apkpure", "google_playstore", "speculate"]
    config_overrides = {"modules": {"apkpure": {"output_folder": str(iukbot_test_dir / "test_apkpure_files")}}}
    apk_file = tempapkfile()

    async def setup_after_prep(self, module_test):
        await module_test.mock_dns({"blacklanternsecurity.com": {"A": ["127.0.0.99"]}})
        module_test.blasthttp_mock.add_response(
            url="https://play.google.com/store/search?q=blacklanternsecurity&c=apps",
            text="""<!DOCTYPE html>
            <html>
            <head>
            <title>"blacklanternsecurity" - Android Apps on Google Play</title>
            </head>
            <body>
            <a href="/store/apps/details?id=com.iukbot.test&pcampaignid=dontmatchme&pli=1"/>
            </body>
            </html>""",
        )
        module_test.blasthttp_mock.add_response(
            url="https://play.google.com/store/apps/details?id=com.iukbot.test",
            text="""<!DOCTYPE html>
            <html>
            <head>
            <title>IUKBOT</title>
            </head>
            <body>
            <meta name="appstore:developer_url" content="https://www.blacklanternsecurity.com">
            </div>
            </div>
            </body>
            </html>""",
        )
        module_test.blasthttp_mock.add_response(
            url="https://d.apkpure.com/b/XAPK/com.iukbot.test?version=latest",
            content=self.apk_file,
            headers={
                "Content-Type": "application/vnd.android.package-archive",
                "Content-Disposition": "attachment; filename=com.iukbot.test.apk",
            },
        )

    def check(self, module_test, events):
        assert len(events) == 6
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "DNS_NAME" and e.data == "blacklanternsecurity.com" and e.scope_distance == 0
            ]
        ), "Failed to emit target DNS_NAME"
        assert 1 == len(
            [e for e in events if e.type == "ORG_STUB" and e.data == "blacklanternsecurity" and e.scope_distance == 0]
        ), "Failed to find ORG_STUB"
        assert 1 == len(
            [
                e
                for e in events
                if e.type == "MOBILE_APP"
                and "android" in e.tags
                and e.data["id"] == "com.iukbot.test"
                and e.data["url"] == "https://play.google.com/store/apps/details?id=com.iukbot.test"
            ]
        ), "Failed to find iukbot android app"
        filesystem_event = [e for e in events if e.type == "FILESYSTEM" and "com.iukbot.test.apk" in e.data["path"]]
        assert 1 == len(filesystem_event), "Failed to download apk"
        file = Path(filesystem_event[0].data["path"])
        assert file.is_file(), "Destination apk doesn't exist"
