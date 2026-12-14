# ChangeLog

## 1.1.1 (12/14/2026)

### Changed

- Regenerated from the latest SDK definitions. No public API changes.

## 1.1.0 (11/26/2026)

### Breaking changes

- Removed the `http_allowed_hosts` argument of `CommunicationConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL.

### Added

- `CommunicationConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_communication.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `feedback` OpenAPI document to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.

## 1.0.0 (10/20/2026)

**Breaking changes**
- The following clients were removed:
  - `NegotiationClient`
- The following members were removed from `CommunicationClient`:
  - `negotiation`
