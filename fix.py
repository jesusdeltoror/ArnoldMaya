import re

files_to_fix = ['sheen.html', 'specular_brdf.html', 'subsurface.html', 'render_settings_arnold.html']

for f in files_to_fix:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # We use single quotes for python string so double quotes inside are literal
    pattern = r'(<div class="ui-content-panel" role="tabpanel" aria-hidden="false" tabindex="-1">).*?(<div class="ui-after-toc"></div>)'
    
    new_content = re.sub(pattern, r'\1\n\2', content, flags=re.DOTALL)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
    
    if 'node-tree' in new_content:
        print(f'{f} STILL has node-tree!')
    else:
        print(f'Fixed {f}')
