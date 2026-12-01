# The named volume exists and uses the local driver.
if wants('volume-created'):
    volume = inspect('volume', PREFIX)
    assert volume['Driver'] == 'local', f'{PREFIX} uses the driver {volume["Driver"]}, not local'

# The note lives in the volume, and the writer container is gone.
if wants('note-kept'):
    volume = inspect('volume', PREFIX)
    note = read_file(Path(volume['Mountpoint']) / 'note.txt')
    assert note == 'kept-139-0101', f'note.txt in {PREFIX} holds {note!r}, not kept-139-0101'
    assert not exists('container', 'writer-139-0101'), 'The container writer-139-0101 still exists'

# The reader runs busybox with the volume at /notes.
if wants('reader-mounted'):
    container = running('reader-139-0101')
    image = container['Config']['Image']
    assert image.startswith('busybox'), f'reader-139-0101 runs {image}, not busybox:1.37.0'
    mounts = [m for m in container['Mounts'] if m.get('Destination') == '/notes']
    assert mounts, 'reader-139-0101 has no mount at /notes'
    assert mounts[0]['Type'] == 'volume' and mounts[0].get('Name') == PREFIX, f'/notes in reader-139-0101 is not the volume {PREFIX}'

# The old volume is removed; the notes volume must stay.
if wants('scratch-removed'):
    assert not exists('volume', 'scratch-139-0101'), 'The volume scratch-139-0101 still exists'
    assert exists('volume', PREFIX), f'The volume {PREFIX} does not exist'
