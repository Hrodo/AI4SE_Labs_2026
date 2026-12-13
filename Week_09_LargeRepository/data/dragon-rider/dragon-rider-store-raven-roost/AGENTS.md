# dragon-rider-store-raven-roost

Maven module for Ehcache-backed stores and caching, including Terracotta integration. Start with `src/main/java/org/dragonrider/ravenroost/DragonRiderRavenRoostWrapper.java`, `src/main/java/org/dragonrider/cache/FeatureCacheProviderRavenRoost.java`, `src/main/java/org/dragonrider/store/RelicVaultRavenRoost.java`.

The module POM starts and stops Terracotta for integration testing. Cache and store fixtures live in src/test/resources.
