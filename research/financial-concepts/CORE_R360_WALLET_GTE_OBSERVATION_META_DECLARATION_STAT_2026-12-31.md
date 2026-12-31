# R360 synthetic file metadata observation
Kanutsanan Pongpanna · original A · local test only
Require exact device/inode/size/mtime_ns tuple before and after prior bounded named-file check. Four field mutations, boolean, different file held. Metadata is a local observation, not proof against all TOCTOU or continuity or authority. Local R359 parent code blob 415d9e1a8cca19b22626a88caa833cb339676256, synthetic fixture. [Code](core-r04/wallet_gte_r360_obs_meta_decl_stat.py) [test](core-r04/test_wallet_gte_r360_obs_meta_decl_stat.py). Next separate canonical stat declaration R361.
