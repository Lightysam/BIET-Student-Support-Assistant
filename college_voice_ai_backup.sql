-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64) 
--
-- Host: localhost    Database: college_voice_ai
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `college_info`
--

DROP TABLE IF EXISTS `college_info`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `college_info` (
  `id` int NOT NULL AUTO_INCREMENT,
  `category` varchar(50) NOT NULL,
  `question` varchar(255) NOT NULL,
  `answer` text NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=43 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `college_info`
--

LOCK TABLES `college_info` WRITE;
/*!40000 ALTER TABLE `college_info` DISABLE KEYS */;
INSERT INTO `college_info` VALUES (1,'college','What is the name of the college?','The college is Birbhum Institute of Engineering and Technology, commonly known as BIET.'),(2,'college','When was BIET established?','Birbhum Institute of Engineering and Technology was established in 1999.'),(3,'location','Where is BIET located?','BIET is located at P.O. Suri, District Birbhum, West Bengal, PIN 731101.'),(4,'courses','What engineering courses are available at BIET?','BIET has offered engineering programmes including Computer Science and Engineering, Electrical Engineering, Electronics and Communication Engineering, Information Technology, Mechanical Engineering, and Civil Engineering.'),(5,'courses','Does BIET have Computer Science and Engineering?','Yes. Computer Science and Engineering is an engineering programme listed for BIET.'),(6,'courses','Does BIET have Electrical Engineering?','Yes. Electrical Engineering is an engineering programme listed for BIET.'),(7,'courses','Does BIET have Electronics and Communication Engineering?','Yes. Electronics and Communication Engineering is an engineering programme listed for BIET.'),(8,'courses','Does BIET have Mechanical Engineering?','Yes. Mechanical Engineering is an engineering programme listed for BIET.'),(9,'courses','Does BIET have Civil Engineering?','Yes. Civil Engineering is an engineering programme listed for BIET.'),(10,'exams','When are the exams?','According to the provisional MAKAUT Academic Calendar 2026-27, Odd Semester CA1 is from 7 September to 12 September 2026, CA2 is from 2 November to 7 November 2026, End Semester CA (ECA) is from 17 November to 21 November 2026, and Theory Examinations are scheduled from 4 December to 19 December 2026. Practical, Sessional and Viva-Voce examinations are from 21 December to 24 December 2026. Even Semester CA1 is from 15 February to 19 February 2027, CA2 is from 29 March to 2 April 2027, and Theory Examinations are from 30 April to 15 May 2027. These dates are tentative and may change.'),(11,'exams_semester_2','When is CA1?','For Semester 2, CA1 is from 15 February 2027 to 19 February 2027.'),(12,'exams_semester_2','When is CA2?','For Semester 2, CA2 is from 29 March 2027 to 2 April 2027.'),(13,'exams_semester_2','When are the theory exams?','For Semester 2, theory examinations are from 30 April 2027 to 15 May 2027.'),(14,'exams_semester_3','When is CA1?','For Semester 3, CA1 is from 7 September 2026 to 12 September 2026.'),(15,'exams_semester_3','When is CA2?','For Semester 3, CA2 is from 2 November 2026 to 7 November 2026.'),(16,'exams_semester_3','When are the theory exams?','For Semester 3, theory examinations are from 4 December 2026 to 19 December 2026.'),(17,'exams_semester_4','When is CA1?','For Semester 4, CA1 is from 15 February 2027 to 19 February 2027.'),(18,'exams_semester_4','When is CA2?','For Semester 4, CA2 is from 29 March 2027 to 2 April 2027.'),(19,'exams_semester_4','When are the theory exams?','For Semester 4, theory examinations are from 30 April 2027 to 15 May 2027.'),(20,'exams_semester_5','When is CA1?','For Semester 5, CA1 is from 7 September 2026 to 12 September 2026.'),(21,'exams_semester_5','When is CA2?','For Semester 5, CA2 is from 2 November 2026 to 7 November 2026.'),(22,'exams_semester_5','When are the theory exams?','For Semester 5, theory examinations are from 4 December 2026 to 19 December 2026.'),(23,'exams_semester_6','When is CA1?','For Semester 6, CA1 is from 15 February 2027 to 19 February 2027.'),(24,'exams_semester_6','When is CA2?','For Semester 6, CA2 is from 29 March 2027 to 2 April 2027.'),(25,'exams_semester_6','When are the theory exams?','For Semester 6, theory examinations are from 30 April 2027 to 15 May 2027.'),(26,'exams_semester_7','When is CA1?','For Semester 7, CA1 is from 7 September 2026 to 12 September 2026.'),(27,'exams_semester_7','When is CA2?','For Semester 7, CA2 is from 2 November 2026 to 7 November 2026.'),(28,'exams_semester_7','When are the theory exams?','For Semester 7, theory examinations are from 4 December 2026 to 19 December 2026.'),(29,'exams_semester_8','When is CA1?','For Semester 8, CA1 is from 15 February 2027 to 19 February 2027.'),(30,'exams_semester_8','When is CA2?','For Semester 8, CA2 is from 29 March 2027 to 2 April 2027.'),(31,'exams_semester_8','When are the theory exams?','For Semester 8, theory examinations are from 30 April 2027 to 15 May 2027.'),(32,'exams_semester_9','When is CA1?','For Semester 9, CA1 is from 7 September 2026 to 12 September 2026.'),(33,'exams_semester_9','When is CA2?','For Semester 9, CA2 is from 2 November 2026 to 7 November 2026.'),(34,'exams_semester_9','When are the theory exams?','For Semester 9, theory examinations are from 4 December 2026 to 19 December 2026.'),(35,'exams_semester_10','When is CA1?','For Semester 10, CA1 is from 15 February 2027 to 19 February 2027.'),(36,'exams_semester_10','When is CA2?','For Semester 10, CA2 is from 29 March 2027 to 2 April 2027.'),(37,'exams_semester_10','When are the theory exams?','For Semester 10, theory examinations are from 30 April 2027 to 15 May 2027.'),(38,'hostel','Does BIET have hostel?','Yes. Hostel accommodation is available for both male and female students with 24/7 security, Wi-Fi, and mess facilities.'),(39,'admission','What is the admission process?','Admission details for BIET are available through the official admission process. Students should check the college admission office or official admission portal for eligibility, application procedure, and required documents.'),(40,'timing','What are the college timings?','The college is open from Monday to Friday, from 9:00 AM to 5:00 PM.'),(42,'fee','What are the college fees?','Fee details are available from the college administration. Please contact the college office for the latest and updated fee structure.');
/*!40000 ALTER TABLE `college_info` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-08-26  1:43:02
