import os

import requests
from db_utils import base, get_auth, repo


def run_query_file(path, success_message, headers):
    with open(path, 'r') as f:
        query = f.read()

    response = requests.post(
        f'{base}/repositories/{repo}/statements',
        data=query,
        headers={**headers, 'Content-Type': 'application/sparql-update'}
    )

    if response.status_code in (200, 204):
        print(success_message)
    else:
        print(response.status_code)
        print(response.content)


def create_repo(config):
    headers = {'Authorization': get_auth()}

    files = {
        'config': (config, open(config, 'rb'))
    }

    response = requests.post(f'{base}/rest/repositories', headers=headers, files=files)

    if response.status_code in (200, 201):
        print('repository created')
    else:
        print(response.status_code)
        print(response.content)

        # return

    run_query_file('graphdb/connector.rq', 'connector to Lucene ready', headers)
    run_query_file('graphdb/autocomplete.rq', 'autocomplete index enabled', headers)

    print('done')


create_repo('graphdb/repo-config.ttl')
