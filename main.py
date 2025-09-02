import requests
from bs4 import BeautifulSoup, NavigableString
import sys
import re
import json
import os
from urllib.parse import urljoin
from pathlib import Path

# --- Helper Functions for Markdown Conversion ---

def get_rich_text(element, base_url):
    """
    Recursively processes an element to convert inline tags like <a> and <code>
    into their Markdown equivalents, preserving text.
    """
    content = ''
    if not hasattr(element, 'children'):
        return element.string or ''

    for child in element.children:
        if isinstance(child, NavigableString):
            # Replace non-breaking spaces and strip whitespace
            content += child.string.replace('\xa0', ' ').strip()
        elif child.name == 'a':
            href = child.get('href', '')
            absolute_href = urljoin(base_url, href)
            link_text = get_rich_text(child, base_url).strip()
            content += f'[{link_text}]({absolute_href})'
        elif child.name == 'code':
            content += f'`{child.get_text(strip=True)}`'
        else:
            content += get_rich_text(child, base_url)
    return content

def convert_table_to_markdown(table, base_url):
    """Converts an HTML table element to a Markdown table."""
    markdown = []
    headers = [get_rich_text(th, base_url).strip() for th in table.select('thead th')]
    if not headers:
        return ""

    markdown.append(f"| {' | '.join(headers)} |")
    markdown.append(f"| {' | '.join(['---'] * len(headers))} |")

    for row in table.select('tbody tr'):
        cells = [get_rich_text(td, base_url).strip().replace('\n', ' ') for td in row.find_all('td')]
        markdown.append(f"| {' | '.join(cells)} |")

    return '\n'.join(markdown)

def convert_element_to_markdown(element, base_url):
    """
    Converts a single BeautifulSoup element to its Markdown representation.
    """
    if not hasattr(element, 'name') or element.name is None:
        return ''

    # Handle headings, which are wrapped in a specific div
    if 'sl-heading-wrapper' in element.get('class', []):
        heading = element.find(['h2', 'h3', 'h4', 'h5'])
        if heading:
            level = int(heading.name[1])
            return f"{'#' * level} {get_rich_text(heading, base_url)}"
        return ''

    # Handle paragraphs
    if element.name == 'p':
        return get_rich_text(element, base_url)

    # Handle code blocks
    if 'expressive-code' in element.get('class', []):
        pre_tag = element.find('pre')
        if pre_tag:
            lang = pre_tag.get('data-language', '')
            code = pre_tag.get_text()
            return f"```{lang}\n{code.strip()}\n```"
        return ''

    # Handle tables
    if element.name == 'table':
        return convert_table_to_markdown(element, base_url)

    # Handle lists
    if element.name == 'ul':
        items = [f"* {get_rich_text(li, base_url)}" for li in element.find_all('li', recursive=False)]
        return '\n'.join(items)

    # Handle horizontal rules
    if element.name == 'hr':
        return '---'

    return '' # Ignore other elements

# --- Functions for JSON Processing and Folder Organization ---

def load_links_json(json_file_path):
    """Load the links JSON file."""
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: JSON file '{json_file_path}' not found.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in '{json_file_path}': {e}")
        return None

def sanitize_filename(name):
    """Sanitize a string to be used as a filename/folder name."""
    # Replace invalid characters with underscores
    invalid_chars = '<>:"/\\|?*'
    sanitized = name
    for char in invalid_chars:
        sanitized = sanitized.replace(char, '_')
    # Remove or replace other problematic characters
    sanitized = re.sub(r'[^\w\-_\. ]', '_', sanitized)
    return sanitized.strip()

def create_folder_structure(base_path, data, current_path=""):
    """Recursively create folder structure and collect URLs with their paths."""
    urls_with_paths = []

    if isinstance(data, dict):
        if 'References' in data:
            # Top level
            for item in data['References']:
                urls_with_paths.extend(create_folder_structure(base_path, item, current_path))
        else:
            # Individual item
            name = data.get('name', 'unnamed')
            url = data.get('url')
            sub_categories = data.get('sub_categories', [])

            # Sanitize the name for folder use
            safe_name = sanitize_filename(name)

            if url:
                # This is a direct URL
                folder_path = os.path.join(base_path, current_path, safe_name) if current_path else os.path.join(base_path, safe_name)
                urls_with_paths.append({
                    'url': url,
                    'folder_path': folder_path,
                    'filename': f"{safe_name}.md"
                })

            if sub_categories:
                # Has sub-categories
                new_path = os.path.join(current_path, safe_name) if current_path else safe_name
                for sub_item in sub_categories:
                    urls_with_paths.extend(create_folder_structure(base_path, sub_item, new_path))

    elif isinstance(data, list):
        # List of items
        for item in data:
            urls_with_paths.extend(create_folder_structure(base_path, item, current_path))

    return urls_with_paths

def scrape_and_save_all(urls_with_paths):
    """Scrape all URLs and save them in their respective folders."""
    results = []

    for item in urls_with_paths:
        url = item['url']
        folder_path = item['folder_path']
        filename = item['filename']

        print(f"Processing: {url}")

        # Create folder if it doesn't exist
        os.makedirs(folder_path, exist_ok=True)

        # Scrape the content
        markdown_content = scrape_to_markdown(url)

        if markdown_content.startswith("Error:") or markdown_content.startswith("An error occurred"):
            print(f"❌ Failed to scrape: {url}")
            print(f"   Error: {markdown_content}")
            results.append({
                'url': url,
                'success': False,
                'error': markdown_content,
                'folder_path': folder_path
            })
            continue

        # Save to file
        full_path = os.path.join(folder_path, filename)
        try:
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(f"# {url}\n\n")
                f.write(markdown_content)
            print(f"✅ Saved to: {full_path}")
            results.append({
                'url': url,
                'success': True,
                'file_path': full_path,
                'folder_path': folder_path
            })
        except IOError as e:
            print(f"❌ Could not save to {full_path}: {e}")
            results.append({
                'url': url,
                'success': False,
                'error': str(e),
                'folder_path': folder_path
            })

    return results

def scrape_to_markdown(url: str):
    """
    Scrapes a Tauri API documentation page and converts its main content to Markdown.
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        main_container = soup.find('main', attrs={'data-pagefind-body': True})
        if not main_container:
            return "Error: Could not find the main content container. Website structure may have changed."

        markdown_parts = []
        
        # 1. Get the main title (H1)
        title_h1 = main_container.find('h1')
        if title_h1:
            markdown_parts.append(f"# {get_rich_text(title_h1, url)}")

        # 2. Find the specific div that holds all the documentation content
        content_div = main_container.find('div', class_='sl-markdown-content')
        if not content_div:
            return "Error: Could not find the 'sl-markdown-content' div. Website structure may have changed."
        
        # 3. Iterate over the direct children of that content div
        for element in content_div.children:
            markdown = convert_element_to_markdown(element, url)
            if markdown:
                markdown_parts.append(markdown)
        
        full_markdown = "\n\n".join(markdown_parts)

        # Final cleanup for excessive newlines
        return re.sub(r'\n{3,}', '\n\n', full_markdown.strip())

    except requests.exceptions.RequestException as e:
        return f"An error occurred during the HTTP request: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

# --- Main Execution ---

if __name__ == "__main__":
    # Parse command line arguments
    json_file_path = "links_to_extract.json"  # Default JSON file
    base_output_dir = "tauri_docs"  # Default output directory

    if len(sys.argv) > 1:
        json_file_path = sys.argv[1]
    if len(sys.argv) > 2:
        base_output_dir = sys.argv[2]

    print("🚀 Tauri Documentation Scraper")
    print(f"📄 JSON file: {json_file_path}")
    print(f"📁 Output directory: {base_output_dir}")
    print("-" * 50)

    # Load the JSON file
    json_data = load_links_json(json_file_path)
    if not json_data:
        sys.exit(1)

    # Create folder structure and get URLs with paths
    print("\n📋 Analyzing JSON structure and planning folder organization...")
    urls_with_paths = create_folder_structure(base_output_dir, json_data)

    print(f"📊 Found {len(urls_with_paths)} URLs to process")
    print("\n📂 Planned folder structure:")
    for item in urls_with_paths:
        rel_path = os.path.relpath(item['folder_path'], base_output_dir)
        print(f"  📄 {rel_path}/{item['filename']} <- {item['url']}")

    # Confirm before proceeding
    print(f"\n⚠️  This will scrape {len(urls_with_paths)} pages and create folders in '{base_output_dir}'")
    if len(urls_with_paths) > 10:
        response = input("Continue? (y/N): ").lower().strip()
        if response not in ['y', 'yes']:
            print("Operation cancelled.")
            sys.exit(0)

    print("\n🔄 Starting scraping process...")
    print("-" * 50)

    # Scrape all URLs and save them
    results = scrape_and_save_all(urls_with_paths)

    # Report results
    print("\n" + "=" * 50)
    print("📈 SCRAPING COMPLETE")
    print("=" * 50)

    successful = [r for r in results if r['success']]
    failed = [r for r in results if not r['success']]

    print(f"✅ Successful: {len(successful)}")
    print(f"❌ Failed: {len(failed)}")

    if successful:
        print("\n✅ Successfully scraped:")
        for result in successful:
            rel_path = os.path.relpath(result['file_path'], base_output_dir)
            print(f"  📄 {rel_path}")

    if failed:
        print("\n❌ Failed to scrape:")
        for result in failed:
            rel_path = os.path.relpath(result['folder_path'], base_output_dir)
            print(f"  📄 {rel_path} <- {result['url']}")
            if 'error' in result:
                print(f"     Error: {result['error']}")

    print(f"\n📁 All files saved in: {os.path.abspath(base_output_dir)}")
    print("🎉 Done!")