from requests import get

def get_latest_release_from_glrd():
    URL = "https://gardenlinux-glrd.s3.eu-central-1.amazonaws.com/releases-stable.json"
    result = get(URL)
    releases = result.json()
    return releases['releases'][-1]['version']['major'], releases['releases'][-2]['version']['major']


def get_latest_patch_release_glrd(release):
    URL = "https://gardenlinux-glrd.s3.eu-central-1.amazonaws.com/releases-patch.json"
    result = get(URL)
    patch_releases = result.json()
    for n in reversed((range(len(patch_releases['releases'])))):
        if release == patch_releases['releases'][n]['version']['major']:
            major = patch_releases['releases'][n]['version']['major']
            minor = patch_releases['releases'][n]['version']['minor']
            return(f"{major}.{minor}") 
