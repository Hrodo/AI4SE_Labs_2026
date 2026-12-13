# dragon-rider-store-spring-sky-charter

Maven module for the Spring Cloud Config bridge. Start with `src/main/java/org/dragonrider/spring/skycharter/source/DragonRiderBootstrapConfiguration.java`, `src/main/java/org/dragonrider/spring/skycharter/source/DragonRiderPropertySourceLocator.java`, `src/main/java/org/dragonrider/spring/skycharter/store/DragonRiderEnvironmentRepository.java`.

Bootstrap registration lives in src/main/resources/META-INF/spring.factories. This directory has its own POM and sits outside the parent reactor.
