/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-11.8.6-MariaDB, for debian-linux-gnu (x86_64)
--
-- Host: localhost    Database: crud_stream_xor
-- ------------------------------------------------------
-- Server version	11.8.6-MariaDB-5ubuntu0.1 from Ubuntu

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `contacts`
--

DROP TABLE IF EXISTS `contacts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `contacts` (
  `id` bigint(20) unsigned NOT NULL AUTO_INCREMENT,
  `name_nonce` varbinary(16) NOT NULL,
  `name_cipher` blob NOT NULL,
  `name_tag` varbinary(32) NOT NULL,
  `email_nonce` varbinary(16) NOT NULL,
  `email_cipher` blob NOT NULL,
  `email_tag` varbinary(32) NOT NULL,
  `phone_nonce` varbinary(16) NOT NULL,
  `phone_cipher` blob NOT NULL,
  `phone_tag` varbinary(32) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `contacts`
--

SET @OLD_AUTOCOMMIT=@@AUTOCOMMIT, @@AUTOCOMMIT=0;
LOCK TABLES `contacts` WRITE;
/*!40000 ALTER TABLE `contacts` DISABLE KEYS */;
INSERT INTO `contacts` VALUES
(1,'Ó°t™Îãï[¿†','Æ ','¯~6tw=Ýßä0|7VFÕ”KŠŽÈP\\o§êÀ¦´','¥åù‹ý›(‹Â,ÿä‡ï','•øˆ‡M·ákî\r:Ž­','õ~0\r¦Uë°žÊé·4OôHîêJÝX[#¯º‚gþ','Ñ‘|ÜëóŽyV`êr(','tbèï=o9e”¯','S¹Y+î¿¡ÿ,¥uµož@eX>†¾H-E²@›±Õê','2026-12-06 10:46:25','2026-12-06 10:54:42'),
(3,'\nÙh\"ÐÄ»<§ÊÒûêÃí','‰¤','9øøÆ;”\'+%9¸l†F-OJ	‹:UÍ õ÷?~§+&','°Ò¥mÚ´Å.BJâ¤MµØ','ç¸”`]hÉVÅ®','ÄÉ±r×‹0wÈrU1¤™Uåõë@xv\"s~ª¶;R¤ƒ','u5¦ÎÝ\ZŽF¬ãcrFò–','Žz²²Hä¤Ÿ£','Á=¯³Ì\ZÖ–ò‚Öy’:™u­¾Lý†nb™„aùèë™','2026-12-06 11:05:42','2026-12-06 11:05:42'),
(4,'ðP	•¢’DFQD`–|','£Ã\'Ýr','7¼xË¹/:iÈa3Ø$yIyìÒ·§¦Ì‰h‚‹D','ÊÑKACk¬XÄ_NŸ4/¨–','ºäÿ@çœ@ÕÓ**ÃÐM\\®','?²Å	’ípnè^å$[ËnnR›†«V:ºº!DŽ‡œ§','ªŠ9=ªOx!åÙ*T\'u','ƒ·iY©€=”\')v-','\0V>òíÜP`vg,«ªj*¨t†G.H–Ac¥Š²\n','2026-12-06 11:43:00','2026-12-06 11:43:00');
/*!40000 ALTER TABLE `contacts` ENABLE KEYS */;
UNLOCK TABLES;
COMMIT;
SET AUTOCOMMIT=@OLD_AUTOCOMMIT;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2026-12-06 18:56:29
