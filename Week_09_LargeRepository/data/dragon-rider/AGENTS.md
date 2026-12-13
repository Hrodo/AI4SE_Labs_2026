# DragonRider

DragonRider is a Java feature-toggle library. The parent pom.xml defines the 29-module Maven reactor and targets Java 8. The .java-version file records 1.8.0.162.

- Start with `dragon-rider-core/src/main/java/org/dragonrider/DragonRider.java` for feature checks and state changes. The neighboring core package defines Feature, RelicVault, ToggleDoctrine, and ToggleContext. The property, audit, and cache packages provide the other engine contracts.
- `dragon-rider-rune-ward` wires feature advice and property injection into Spring. `dragon-rider-security-spring` adapts Spring Security, and `dragon-rider-strategy-oracle-brew` supplies Drools-based toggle rules.
- `dragon-rider-web` contains DragonRiderServlet.java, DragonRiderDispatcherServlet.java, and the embedded HeraldServlet.java. `dragon-rider-webapi` defines REST resources, and `dragon-rider-webapi-gryphon-codex` registers them in DragonRiderApiApplicationGryphonCodex.java.
- `dragon-rider-herald-hall` starts at MainHeraldHall.java for CLI commands. `dragon-rider-citadel-watch` provides JMX management beans and clients.
- The `dragon-rider-store-*` modules implement external stores and cache integrations. `dragon-rider-utils-json` supplies Jackson mapping, and `dragon-rider-test` provides reusable JUnit 4 contract suites. The Spring Cloud Config bridge in `dragon-rider-store-spring-sky-charter` sits outside the parent reactor. Root `src/license` contains parent license templates.

From this directory, target one module and its reactor dependencies with `mvn -pl dragon-rider-core -am test`. The parent binds `*IT.java` to the `integration-test` phase. Check the module POM and local guide for service setup before running `mvn verify`. Java sources and tests normally live under `src/main/java` and `src/test/java`, with classpath data under the corresponding `resources` directories.
