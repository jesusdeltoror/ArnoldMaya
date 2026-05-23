import re
import os
import glob

def process_file(filepath):
    # skip index.html since it's already in the desired format
    if os.path.basename(filepath) == 'index.html':
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    new_header = '''<div id="ui-header-area">
          <div data-athena-component="Header">
            <header role="banner">
              <div id="ui-header">
                <div class="ui-product-title"><a rel="home" href="."><img src="images/product-title.png" alt=""></a>
                </div>
              </div>
            </header>
          </div>
        </div>'''

    # 1. Header
    html = re.sub(r'<div id="ui-header-area">.*?</header></div></div>', new_header, html, flags=re.DOTALL)

    # 2. TOC Sidebar
    html = re.sub(r'<div class="toc ui-sidebar">.*?</ul></div></div></div></div></div>\n?', '', html, flags=re.DOTALL)

    # 3. Was this helpful
    html = re.sub(r'<div class="was-this-helpful">.*?<form class="was-this-helpful__feedback" aria-hidden="true"></form></div></div>', '', html, flags=re.DOTALL)

    # 4. Footer
    html = re.sub(r'<div id="ui-footer-area">.*?</nav></div></footer></div></div>\n?', '', html, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Processed {os.path.basename(filepath)}")

target_dir = r'g:\My Drive\02 UPGOP\01_Materias\IAEV\09-Rendering\Arnold_Standard_Surface'
html_files = glob.glob(os.path.join(target_dir, '*.html'))

for file in html_files:
    process_file(file)

print("All files processed.")
