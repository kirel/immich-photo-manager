# Immich API Key Permissions

Immich API keys can be restricted to fine-grained permissions. For the smoothest experience, create a dedicated API key for `immich-photo-manager` in Immich under **User Settings -> API Keys** and grant the permissions below.

The exact permission names can vary slightly between Immich releases. Current Immich versions use `albumAsset.create` and `albumAsset.delete`; older releases may show these as `album.addAsset` and `album.removeAsset`.

## Recommended Full-Feature Key

Use this set when you want all MCP tools and skills to work:

```text
asset.read
asset.view
asset.update
asset.delete
asset.upload
timeline.read
album.read
album.create
album.update
album.delete
albumAsset.create
albumAsset.delete
sharedLink.read
sharedLink.create
sharedLink.update
sharedLink.delete
person.read
person.update
person.statistics
person.merge
face.read
face.update
duplicate.read
duplicate.delete
tag.read
tag.create
tag.update
tag.delete
tag.asset
server.statistics
server.versionCheck
```

## Read-Only Key

Use this set for search, browsing, reports, thumbnails, galleries, and status checks without write access:

```text
asset.read
asset.view
timeline.read
album.read
sharedLink.read
person.read
person.statistics
face.read
duplicate.read
tag.read
server.statistics
server.versionCheck
```

This read-only key cannot create albums, update metadata, rotate photos, upload assets, edit tags, manage shared links, merge people, reassign faces, or move assets to trash.

## Optional Permission

```text
job.create
```

Only grant `job.create` if you intentionally expose or use tooling that triggers Immich asset jobs, such as thumbnail regeneration. The current user-facing MCP tool set does not require it for normal operation.

## Permission Mapping

| MCP capability | Immich permissions |
|----------------|--------------------|
| Connection and status | `server.statistics`, `server.versionCheck` |
| Asset metadata and search | `asset.read`, `timeline.read` |
| Thumbnails and previews | `asset.view` |
| Asset metadata updates and non-destructive edits | `asset.update` |
| Uploads | `asset.upload` |
| Trash, restore, and permanent delete | `asset.delete` |
| Albums | `album.read`, `album.create`, `album.update`, `album.delete`, `albumAsset.create`, `albumAsset.delete` |
| Shared links | `sharedLink.read`, `sharedLink.create`, `sharedLink.update`, `sharedLink.delete` |
| People | `person.read`, `person.update`, `person.statistics`, `person.merge` |
| Faces | `face.read`, `face.update` |
| Duplicates | `duplicate.read`, `duplicate.delete` |
| Tags | `tag.read`, `tag.create`, `tag.update`, `tag.delete`, `tag.asset` |
| Asset jobs | `job.create` |
