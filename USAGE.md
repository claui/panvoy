<!-- markdownlint-configure-file { "MD025": false } -->

# Synopsis

```shell
panvoy COMMAND [ARGS...]
```

# Commands

`COMMAND` is one of the following:

`parse_jrpn_url`
: Parses a JRPN URL to an internal dictionary.
: Takes the URL as a single argument, which must start with:
: `https://jrpn.jovial.com/run/index.html`

# Environment

Panvoy supports the following environment variable:

`PANVOY_DEBUG`
: If set to a non-zero value, causes Panvoy to enable debug-level
: logging.
: Also prints stack traces for errors where it normally would not.
