import os
import re
from urllib.parse import unquote

def check_files():
    html_files = [f for f in os.listdir('.') if f.endswith('.html')]
    all_files = set(os.listdir('.'))
    
    # Regular expressions for src and href attributes
    src_pattern = re.compile(r'src=["\'](.*?)["\']', re.IGNORECASE)
    href_pattern = re.compile(r'href=["\'](.*?)["\']', re.IGNORECASE)
    
    issues = []
    
    for html_file in html_files:
        with open(html_file, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            
            # Find all links
            srcs = src_pattern.findall(content)
            hrefs = href_pattern.findall(content)
            
            links_to_check = srcs + hrefs
            
            for link in links_to_check:
                if link.startswith(('http://', 'https://', 'mailto:', 'tel:', '#', 'data:')):
                    continue
                if link == "":
                    continue
                    
                # Decode URL encoded characters (like %20 to space)
                decoded_link = unquote(link)
                
                # Check if it exists
                # Handle query params or fragments if present (though local files rarely have them)
                clean_link = decoded_link.split('?')[0].split('#')[0]
                
                if clean_link not in all_files:
                    issues.append(f"{html_file}: Missing file '{clean_link}' (Original link: '{link}')")
                    
    for issue in issues:
        print(issue)
        
if __name__ == '__main__':
    check_files()
