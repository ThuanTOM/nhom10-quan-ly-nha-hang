# Dung file jar bang Maven, roi chay tren anh chi co JRE.
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /src
COPY pom.xml .
RUN mvn -B -q dependency:go-offline
COPY src ./src
# Test da chay o buoc rieng cua pipeline
RUN mvn -B -q package -DskipTests

FROM eclipse-temurin:21-jre
WORKDIR /app
RUN useradd --system nhahang
COPY --from=build /src/target/*.jar app.jar
USER nhahang
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
