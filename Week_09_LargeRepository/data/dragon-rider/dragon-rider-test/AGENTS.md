# dragon-rider-test

Maven module for shared JUnit test support for DragonRider modules. Start with `src/main/java/org/dragonrider/test/store/RelicVaultTestSupport.java`, `src/main/java/org/dragonrider/test/propertystore/PropertyStoreTestSupport.java`, `src/main/java/org/dragonrider/test/audit/EventRepositoryTestSupport.java`, `src/main/java/org/dragonrider/test/AssertDragonRider.java`.

Backend adapters can reuse these contract suites. Their self-tests use in-memory implementations.
