#Problem list of versions to sort
#Related to #165 where this time we have a list of versions to sort.

def version_key(v):
    return tuple(int(x) for x in v.split('.'))

def sort_versions(versions):
    versions.sort(key=version_key)
    return versions

def main():
    versions = ["1.10.2", "1.2.1", "1.0.5", "2.0", "1.2"]
    print(sort_versions(versions))
main()


