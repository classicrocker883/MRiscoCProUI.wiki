#!/usr/bin/env python3
#

import re, requests
from datetime import datetime, timedelta

try:
    import emoji
except ImportError:
    exit("Failed to install the 'emoji' module. Please try running 'pip install emoji' manually.")

def fetch_commits(url, params):
    """Fetches commits from the GitHub API, handling pagination."""
    commits = []
    while True:
        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()
            if len(data) == 0:
                break
            commits.extend(data)
            if 'Link' in response.headers:
                links = response.headers['Link'].split(',')
                url = None
                for link in links:
                    if 'rel="next"' in link:
                        url = link.split(';')[0].strip('<>')
                        break
                if url is None:
                    break
            else:
                break
        else:
            print(f"Failed to fetch commits: {response.status_code}")
            # Raise a more specific error for clarity
            raise ConnectionError(f"Error: Failed to fetch commits: {response.status_code}")
    return commits

url = 'https://api.github.com/repos/MarlinFirmware/Marlin/commits'
params = {'per_page': 100, 'since': (datetime.now() - timedelta(days=90)).isoformat()}
commits = fetch_commits(url, params)

with open('output_HTML_commits.txt', 'w', encoding='utf-8') as file:
    file.write('<ul>\n')
    for commit in commits:
        commit_date_str = commit.get('commit', {}).get('author', {}).get('date')
        if commit_date_str:
            commit_date = datetime.strptime(commit_date_str, '%Y-%m-%dT%H:%M:%SZ')

            if commit_date >= (datetime.now() - timedelta(days=90)) and not commit.get('commit', {}).get('message', '').startswith('[cron]'):
                message = commit['commit']['message'].split('\n')[0]

                # Emoji Extraction
                emojis = emoji.emoji_list(message)
                emojis_list = [emoji_data['emoji'] for emoji_data in emojis]
                emoji_str = ''.join(emojis_list)
                emoji_str = re.sub(r'[\s\u200B\u200D\uFE0F\u00A0]+$', '', emoji_str)  # Clean trailing invisible chars

                # Remove the whole emoji string once from message
                message = message.replace(emoji_str, '', len(emojis_list))
                message = message.lstrip()
                # Also remove zero-width or invisible chars at start of message
                message = re.sub(r'^[\u200B\u200D\uFE0F\u00A0\s]+', '', message)

                display_prefix = f'{emoji_str} ' if emoji_str else ''

                commit_id_match = re.search(r'\s*\(#(\d+)\)', message)

                if commit_id_match:
                    commit_id = commit_id_match.group(1)
                    description = re.sub(r'\s*\(#\d+\)', '', message)
                    line = f'<li>{display_prefix}<a href="https://github.com/MarlinFirmware/Marlin/pull/{commit_id}">{description}</a></li>\n'
                else:
                    line = f'<li>{display_prefix}{message}</li>\n'

                # Normalize multiple spaces to single space in the whole line
                line = re.sub(r'\s{2,}', ' ', line).strip() + '\n'

                file.write(line)
    file.write('</ul>')
