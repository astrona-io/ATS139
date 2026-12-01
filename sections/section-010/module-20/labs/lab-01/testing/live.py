SITE = '/home/student/site-139-0201'
EXPORT = '/home/student/export-139-0201'

def mount_at(container, destination):
    mounts = [m for m in container['Mounts'] if m.get('Destination') == destination]
    assert mounts, f'{container["Name"].lstrip("/")} has no mount at {destination}'
    return mounts[0]

# nginx runs and serves the page that was updated on the host.
if wants('site-served'):
    container = running(PREFIX)
    image = container['Config']['Image']
    assert image.startswith('nginx'), f'{PREFIX} runs {image}, not nginx:1.30.8-alpine'
    page = read_file(STUDENT / 'site-139-0201' / 'index.html')
    assert 'updated-139-0201' in page, 'index.html on the host does not contain updated-139-0201'
    body = http_get('http://127.0.0.1:8139/')
    assert 'updated-139-0201' in body, 'Port 8139 does not serve the updated page'

# The site folder is a read-only bind mount.
if wants('site-read-only'):
    mount = mount_at(running(PREFIX), '/usr/share/nginx/html')
    assert mount['Type'] == 'bind', f'/usr/share/nginx/html is a {mount["Type"]} mount, not a bind mount'
    assert mount['Source'] == SITE, f'/usr/share/nginx/html comes from {mount["Source"]}, not {SITE}'
    assert mount['RW'] is False, '/usr/share/nginx/html is not read-only'

# The export container wrote the report through a writable bind mount.
if wants('export-written'):
    mount = mount_at(inspect('container', 'export-139-0201'), '/out')
    assert mount['Type'] == 'bind', f'/out is a {mount["Type"]} mount, not a bind mount'
    assert mount['Source'] == EXPORT, f'/out comes from {mount["Source"]}, not {EXPORT}'
    assert mount['RW'] is True, '/out is not writable'
    report = read_file(STUDENT / 'export-139-0201' / 'report.txt')
    assert report == 'export-139-0201', f'report.txt holds {report!r}, not export-139-0201'
