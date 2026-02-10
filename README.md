# Moccasin Project

🐍 Welcome to our Moccasin Airdrop project!

1. Airdrop tokens to X number of people
   1. Let people claim via a `claim` function
2. Not have to store X people in a list or mapping on chain

## Quickstart
1. Make a Merkle Tree, give a merkle_output.json file.

```bash
mox run make_merkle
```

2. Deploy to a fake local network that titanoboa automatically spins up!

```bash
mox run deploy_merkle
```

3. Run tests

```
mox test -s
```

_For documentation, please run `mox --help` or visit [the Moccasin documentation](https://cyfrin.github.io/moccasin)_
