/*
 Navicat Premium Dump SQL

 Source Server         : stduy
 Source Server Type    : MySQL
 Source Server Version : 80036 (8.0.36)
 Source Host           : localhost:3306
 Source Schema         : db_admin

 Target Server Type    : MySQL
 Target Server Version : 80036 (8.0.36)
 File Encoding         : 65001

 Date: 19/07/2025 17:42:48
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for auth_group
-- ----------------------------
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group
-- ----------------------------

-- ----------------------------
-- Table structure for auth_group_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_group_permissions_group_id_permission_id_0cd325b0_uniq`(`group_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for auth_permission
-- ----------------------------
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_permission_content_type_id_codename_01ab375a_uniq`(`content_type_id` ASC, `codename` ASC) USING BTREE,
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 45 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_permission
-- ----------------------------
INSERT INTO `auth_permission` VALUES (1, 'Can add permission', 1, 'add_permission');
INSERT INTO `auth_permission` VALUES (2, 'Can change permission', 1, 'change_permission');
INSERT INTO `auth_permission` VALUES (3, 'Can delete permission', 1, 'delete_permission');
INSERT INTO `auth_permission` VALUES (4, 'Can view permission', 1, 'view_permission');
INSERT INTO `auth_permission` VALUES (5, 'Can add group', 2, 'add_group');
INSERT INTO `auth_permission` VALUES (6, 'Can change group', 2, 'change_group');
INSERT INTO `auth_permission` VALUES (7, 'Can delete group', 2, 'delete_group');
INSERT INTO `auth_permission` VALUES (8, 'Can view group', 2, 'view_group');
INSERT INTO `auth_permission` VALUES (9, 'Can add user', 3, 'add_user');
INSERT INTO `auth_permission` VALUES (10, 'Can change user', 3, 'change_user');
INSERT INTO `auth_permission` VALUES (11, 'Can delete user', 3, 'delete_user');
INSERT INTO `auth_permission` VALUES (12, 'Can view user', 3, 'view_user');
INSERT INTO `auth_permission` VALUES (13, 'Can add content type', 4, 'add_contenttype');
INSERT INTO `auth_permission` VALUES (14, 'Can change content type', 4, 'change_contenttype');
INSERT INTO `auth_permission` VALUES (15, 'Can delete content type', 4, 'delete_contenttype');
INSERT INTO `auth_permission` VALUES (16, 'Can view content type', 4, 'view_contenttype');
INSERT INTO `auth_permission` VALUES (17, 'Can add session', 5, 'add_session');
INSERT INTO `auth_permission` VALUES (18, 'Can change session', 5, 'change_session');
INSERT INTO `auth_permission` VALUES (19, 'Can delete session', 5, 'delete_session');
INSERT INTO `auth_permission` VALUES (20, 'Can view session', 5, 'view_session');
INSERT INTO `auth_permission` VALUES (21, 'Can add sys user', 6, 'add_sysuser');
INSERT INTO `auth_permission` VALUES (22, 'Can change sys user', 6, 'change_sysuser');
INSERT INTO `auth_permission` VALUES (23, 'Can delete sys user', 6, 'delete_sysuser');
INSERT INTO `auth_permission` VALUES (24, 'Can view sys user', 6, 'view_sysuser');
INSERT INTO `auth_permission` VALUES (25, 'Can add sys user', 7, 'add_sysuser');
INSERT INTO `auth_permission` VALUES (26, 'Can change sys user', 7, 'change_sysuser');
INSERT INTO `auth_permission` VALUES (27, 'Can delete sys user', 7, 'delete_sysuser');
INSERT INTO `auth_permission` VALUES (28, 'Can view sys user', 7, 'view_sysuser');
INSERT INTO `auth_permission` VALUES (29, 'Can add sys menu', 8, 'add_sysmenu');
INSERT INTO `auth_permission` VALUES (30, 'Can change sys menu', 8, 'change_sysmenu');
INSERT INTO `auth_permission` VALUES (31, 'Can delete sys menu', 8, 'delete_sysmenu');
INSERT INTO `auth_permission` VALUES (32, 'Can view sys menu', 8, 'view_sysmenu');
INSERT INTO `auth_permission` VALUES (33, 'Can add sys role', 9, 'add_sysrole');
INSERT INTO `auth_permission` VALUES (34, 'Can change sys role', 9, 'change_sysrole');
INSERT INTO `auth_permission` VALUES (35, 'Can delete sys role', 9, 'delete_sysrole');
INSERT INTO `auth_permission` VALUES (36, 'Can view sys role', 9, 'view_sysrole');
INSERT INTO `auth_permission` VALUES (37, 'Can add sys role menu', 10, 'add_sysrolemenu');
INSERT INTO `auth_permission` VALUES (38, 'Can change sys role menu', 10, 'change_sysrolemenu');
INSERT INTO `auth_permission` VALUES (39, 'Can delete sys role menu', 10, 'delete_sysrolemenu');
INSERT INTO `auth_permission` VALUES (40, 'Can view sys role menu', 10, 'view_sysrolemenu');
INSERT INTO `auth_permission` VALUES (41, 'Can add sys user role', 11, 'add_sysuserrole');
INSERT INTO `auth_permission` VALUES (42, 'Can change sys user role', 11, 'change_sysuserrole');
INSERT INTO `auth_permission` VALUES (43, 'Can delete sys user role', 11, 'delete_sysuserrole');
INSERT INTO `auth_permission` VALUES (44, 'Can view sys user role', 11, 'view_sysuserrole');

-- ----------------------------
-- Table structure for auth_user
-- ----------------------------
DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE `auth_user`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `last_login` datetime(6) NULL DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `first_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `last_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_user
-- ----------------------------

-- ----------------------------
-- Table structure for auth_user_groups
-- ----------------------------
DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE `auth_user_groups`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_user_groups_user_id_group_id_94350c0c_uniq`(`user_id` ASC, `group_id` ASC) USING BTREE,
  INDEX `auth_user_groups_group_id_97559544_fk_auth_group_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_user_groups
-- ----------------------------

-- ----------------------------
-- Table structure for auth_user_user_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE `auth_user_user_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq`(`user_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_user_user_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for django_content_type
-- ----------------------------
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `model` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `django_content_type_app_label_model_76bd3d3b_uniq`(`app_label` ASC, `model` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 12 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_content_type
-- ----------------------------
INSERT INTO `django_content_type` VALUES (2, 'auth', 'group');
INSERT INTO `django_content_type` VALUES (1, 'auth', 'permission');
INSERT INTO `django_content_type` VALUES (3, 'auth', 'user');
INSERT INTO `django_content_type` VALUES (4, 'contenttypes', 'contenttype');
INSERT INTO `django_content_type` VALUES (6, 'login', 'sysuser');
INSERT INTO `django_content_type` VALUES (5, 'sessions', 'session');
INSERT INTO `django_content_type` VALUES (8, 'user', 'sysmenu');
INSERT INTO `django_content_type` VALUES (9, 'user', 'sysrole');
INSERT INTO `django_content_type` VALUES (10, 'user', 'sysrolemenu');
INSERT INTO `django_content_type` VALUES (7, 'user', 'sysuser');
INSERT INTO `django_content_type` VALUES (11, 'user', 'sysuserrole');

-- ----------------------------
-- Table structure for django_migrations
-- ----------------------------
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 25 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_migrations
-- ----------------------------
INSERT INTO `django_migrations` VALUES (1, 'contenttypes', '0001_initial', '2024-07-09 14:50:34.474951');
INSERT INTO `django_migrations` VALUES (2, 'contenttypes', '0002_remove_content_type_name', '2024-07-09 14:50:34.534790');
INSERT INTO `django_migrations` VALUES (3, 'auth', '0001_initial', '2024-07-09 14:50:35.112246');
INSERT INTO `django_migrations` VALUES (4, 'auth', '0002_alter_permission_name_max_length', '2024-07-09 14:50:35.149171');
INSERT INTO `django_migrations` VALUES (5, 'auth', '0003_alter_user_email_max_length', '2024-07-09 14:50:35.168120');
INSERT INTO `django_migrations` VALUES (6, 'auth', '0004_alter_user_username_opts', '2024-07-09 14:50:35.180088');
INSERT INTO `django_migrations` VALUES (7, 'auth', '0005_alter_user_last_login_null', '2024-07-09 14:50:35.213000');
INSERT INTO `django_migrations` VALUES (8, 'auth', '0006_require_contenttypes_0002', '2024-07-09 14:50:35.215991');
INSERT INTO `django_migrations` VALUES (9, 'auth', '0007_alter_validators_add_error_messages', '2024-07-09 14:50:35.221976');
INSERT INTO `django_migrations` VALUES (10, 'auth', '0008_alter_user_username_max_length', '2024-07-09 14:50:35.252896');
INSERT INTO `django_migrations` VALUES (11, 'auth', '0009_alter_user_last_name_max_length', '2024-07-09 14:50:35.290794');
INSERT INTO `django_migrations` VALUES (12, 'auth', '0010_alter_group_name_max_length', '2024-07-09 14:50:35.306752');
INSERT INTO `django_migrations` VALUES (13, 'auth', '0011_update_proxy_permissions', '2024-07-09 14:50:35.312736');
INSERT INTO `django_migrations` VALUES (14, 'auth', '0012_alter_user_first_name_max_length', '2024-07-09 14:50:35.349637');
INSERT INTO `django_migrations` VALUES (15, 'login', '0001_initial', '2024-07-09 14:50:35.366593');
INSERT INTO `django_migrations` VALUES (16, 'sessions', '0001_initial', '2024-07-09 14:50:35.393520');
INSERT INTO `django_migrations` VALUES (17, 'login', '0002_alter_sysuser_avatar_alter_sysuser_create_time_and_more', '2024-07-09 14:58:22.545617');
INSERT INTO `django_migrations` VALUES (18, 'login', '0003_alter_sysuser_status', '2024-07-09 15:03:30.965757');
INSERT INTO `django_migrations` VALUES (19, 'user', '0001_initial', '2024-07-10 13:52:28.589148');
INSERT INTO `django_migrations` VALUES (20, 'user', '0002_alter_sysuser_username', '2024-07-14 07:18:45.451121');
INSERT INTO `django_migrations` VALUES (21, 'user', '0003_sysmenu_sysrole_sysrolemenu_sysuserrole', '2024-07-29 10:36:29.775604');
INSERT INTO `django_migrations` VALUES (22, 'user', '0004_alter_sysmenu_order_num_alter_sysmenu_parent_id', '2024-07-29 10:36:29.788568');
INSERT INTO `django_migrations` VALUES (23, 'user', '0005_alter_sysmenu_table_alter_sysrole_table_and_more', '2024-07-29 10:38:05.222498');
INSERT INTO `django_migrations` VALUES (24, 'user', '0006_alter_sysuser_status', '2024-08-12 14:34:46.355542');

-- ----------------------------
-- Table structure for django_session
-- ----------------------------
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session`  (
  `session_key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`) USING BTREE,
  INDEX `django_session_expire_date_a5c62663`(`expire_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_session
-- ----------------------------

-- ----------------------------
-- Table structure for sys_menu
-- ----------------------------
DROP TABLE IF EXISTS `sys_menu`;
CREATE TABLE `sys_menu`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `icon` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `parent_id` int NULL DEFAULT NULL,
  `order_num` int NULL DEFAULT NULL,
  `path` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `component` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `menu_type` varchar(1) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `perms` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `create_time` date NULL DEFAULT NULL,
  `update_time` date NULL DEFAULT NULL,
  `remark` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 39 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_menu
-- ----------------------------
INSERT INTO `sys_menu` VALUES (1, '系统管理', 'system', 0, 1, '/sys', '', 'M', '', '2024-07-04', '2024-07-04', '系统管理目录');
INSERT INTO `sys_menu` VALUES (2, '业务管理', 'monitor', 0, 2, '/bsns', '', 'M', '', '2024-07-04', '2024-07-04', '业务管理目录');
INSERT INTO `sys_menu` VALUES (3, '用户管理', 'user', 1, 1, '/sys/user', 'sys/user/index', 'C', 'system:user:list', '2024-07-04', '2024-07-04', '用户管理菜单');
INSERT INTO `sys_menu` VALUES (4, '角色管理', 'peoples', 1, 2, '/sys/role', 'sys/role/index', 'C', 'system:role:list', '2024-07-04', '2024-07-04', '角色管理菜单');
INSERT INTO `sys_menu` VALUES (5, '菜单管理', 'tree-table', 1, 3, '/sys/menu', 'sys/menu/index', 'C', 'system:menu:list', '2024-07-04', '2024-07-04', '菜单管理菜单');
INSERT INTO `sys_menu` VALUES (6, '部门管理', 'tree', 2, 1, '/bsns/department', 'bsns/Department', 'C', '', '2024-07-04', '2024-07-04', '部门管理菜单');
INSERT INTO `sys_menu` VALUES (7, '岗位管理', 'post', 2, 2, '/bsns/post', 'bsns/Post', 'C', '', '2024-07-04', '2024-07-04', '岗位管理菜单');

-- ----------------------------
-- Table structure for sys_role
-- ----------------------------
DROP TABLE IF EXISTS `sys_role`;
CREATE TABLE `sys_role`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `code` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `create_time` date NULL DEFAULT NULL,
  `update_time` date NULL DEFAULT NULL,
  `remark` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 25 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_role
-- ----------------------------
INSERT INTO `sys_role` VALUES (1, '超级管理员', 'admin', '2024-07-04', '2024-07-04', '拥有系统最高权限');
INSERT INTO `sys_role` VALUES (2, '系统管理员', 'system', '2024-07-04', '2024-07-04', '负责全局配置');
INSERT INTO `sys_role` VALUES (3, '安全管理员', 'security', '2024-07-04', '2024-07-04', '负责信息安全');
INSERT INTO `sys_role` VALUES (4, '模块管理员', 'module', '2024-07-04', '2024-07-04', '按业务管理权限');
INSERT INTO `sys_role` VALUES (5, '用户管理员', 'user', '2024-07-04', '2024-07-04', '负责基础信息维护');
INSERT INTO `sys_role` VALUES (6, '普通用户', 'common', '2024-07-04', '2024-07-04', '拥有基础操作权');
INSERT INTO `sys_role` VALUES (19, '测试角色1', 'text1', '2024-07-04', '2024-07-04', '');
INSERT INTO `sys_role` VALUES (20, '测试角色2', 'test2', '2024-07-04', '2024-07-04', '');
INSERT INTO `sys_role` VALUES (24, '外部合作方', 'surface', '2025-07-03', '2025-07-03', '');

-- ----------------------------
-- Table structure for sys_role_menu
-- ----------------------------
DROP TABLE IF EXISTS `sys_role_menu`;
CREATE TABLE `sys_role_menu`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `menu_id` int NOT NULL,
  `role_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_sysrolemenu_menu_id_6f982adf_fk_user_sysmenu_id`(`menu_id` ASC) USING BTREE,
  INDEX `user_sysrolemenu_role_id_badf5c8e_fk_user_sysrole_id`(`role_id` ASC) USING BTREE,
  CONSTRAINT `user_sysrolemenu_menu_id_6f982adf_fk_user_sysmenu_id` FOREIGN KEY (`menu_id`) REFERENCES `sys_menu` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `user_sysrolemenu_role_id_badf5c8e_fk_user_sysrole_id` FOREIGN KEY (`role_id`) REFERENCES `sys_role` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 128 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_role_menu
-- ----------------------------
INSERT INTO `sys_role_menu` VALUES (106, 1, 1);
INSERT INTO `sys_role_menu` VALUES (107, 3, 1);
INSERT INTO `sys_role_menu` VALUES (108, 4, 1);
INSERT INTO `sys_role_menu` VALUES (109, 5, 1);
INSERT INTO `sys_role_menu` VALUES (110, 2, 1);
INSERT INTO `sys_role_menu` VALUES (111, 6, 1);
INSERT INTO `sys_role_menu` VALUES (112, 7, 1);
INSERT INTO `sys_role_menu` VALUES (114, 1, 2);
INSERT INTO `sys_role_menu` VALUES (115, 3, 2);
INSERT INTO `sys_role_menu` VALUES (116, 4, 2);
INSERT INTO `sys_role_menu` VALUES (117, 5, 2);
INSERT INTO `sys_role_menu` VALUES (118, 2, 2);
INSERT INTO `sys_role_menu` VALUES (119, 6, 2);
INSERT INTO `sys_role_menu` VALUES (120, 7, 2);
INSERT INTO `sys_role_menu` VALUES (121, 1, 6);
INSERT INTO `sys_role_menu` VALUES (122, 3, 6);
INSERT INTO `sys_role_menu` VALUES (123, 4, 6);
INSERT INTO `sys_role_menu` VALUES (124, 5, 6);
INSERT INTO `sys_role_menu` VALUES (125, 2, 6);
INSERT INTO `sys_role_menu` VALUES (126, 6, 6);
INSERT INTO `sys_role_menu` VALUES (127, 7, 6);

-- ----------------------------
-- Table structure for sys_user
-- ----------------------------
DROP TABLE IF EXISTS `sys_user`;
CREATE TABLE `sys_user`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `avatar` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `email` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `phonenumber` varchar(11) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `login_date` date NULL DEFAULT NULL,
  `status` int NULL DEFAULT NULL,
  `create_time` date NULL DEFAULT NULL,
  `update_time` date NULL DEFAULT NULL,
  `remark` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `sys_user_username_cfae0fd2_uniq`(`username` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 25 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_user
-- ----------------------------
INSERT INTO `sys_user` VALUES (1, 'python222', 'e10adc3949ba59abbe56e057f20f883e', '20240808230603.jpg', 'caofeng2014@126.com', '18862857104', '2024-08-08', 1, '2024-08-08', '2024-08-08', '超级管理员');
INSERT INTO `sys_user` VALUES (3, '顾言', 'e10adc3949ba59abbe56e057f20f883e', '20240808230603.jpg', '236746778@qq.com', '14705653160', '2024-08-08', 1, '2024-08-08', '2025-07-03', '测试用户');
INSERT INTO `sys_user` VALUES (6, '林夕', '1', '20240808230603.jpg', 'linxi5789@126.com', '18658357946', NULL, 1, NULL, '2025-07-03', NULL);
INSERT INTO `sys_user` VALUES (7, '周明远', '1', '20240808230603.jpg', '36175434@qq.com', '16736892567', NULL, 1, NULL, '2025-07-03', NULL);
INSERT INTO `sys_user` VALUES (8, '卢泽宇', '1', '20240808230603.jpg', '6478467198@qq.com', '15757375799', NULL, 0, NULL, '2025-07-03', NULL);
INSERT INTO `sys_user` VALUES (11, '盛耀', '1', '20240808230603.jpg', 'shengyao@gmail.com', '16865486489', NULL, 1, NULL, '2025-07-03', NULL);
INSERT INTO `sys_user` VALUES (15, 'jack', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', 'caofeng2014@126.com', '18862857104', NULL, 0, '2024-08-13', '2024-08-13', '禁用用户测试4');
INSERT INTO `sys_user` VALUES (17, 'marry', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', '648732948@qq.com', '15586521012', NULL, 1, '2024-09-05', '2025-07-03', '');
INSERT INTO `sys_user` VALUES (18, '杨佳欣', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', '2026814385@qq.com', '18523097745', NULL, 1, '2025-06-30', NULL, '');
INSERT INTO `sys_user` VALUES (19, '卢酉杰董事长', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', 'luyoujie@gmaill.com', '17544543244', NULL, 1, '2025-06-30', NULL, '董事长大人！！！');
INSERT INTO `sys_user` VALUES (20, '黎明', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', 'liming5136@126.com', '15656734567', NULL, 1, '2025-07-03', NULL, '');
INSERT INTO `sys_user` VALUES (21, '刘强', 'e10adc3949ba59abbe56e057f20f883e', '20250718153339.png', '22222@qq.com', '17505530906', NULL, 1, '2025-07-03', NULL, '');
INSERT INTO `sys_user` VALUES (22, '孔紫彦', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', '234324@qq.com', '17505530906', NULL, 1, '2025-07-19', NULL, '');
INSERT INTO `sys_user` VALUES (23, '刘一', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', '11111@qq.com', '15356780987', NULL, 1, '2025-07-19', NULL, '');
INSERT INTO `sys_user` VALUES (24, '刘二', 'e10adc3949ba59abbe56e057f20f883e', 'default.jpg', '22222@qq.com', '14398786655', NULL, 1, '2025-07-19', NULL, '');

-- ----------------------------
-- Table structure for sys_user_role
-- ----------------------------
DROP TABLE IF EXISTS `sys_user_role`;
CREATE TABLE `sys_user_role`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `role_id` int NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_sysuserrole_role_id_24469268_fk_user_sysrole_id`(`role_id` ASC) USING BTREE,
  INDEX `user_sysuserrole_user_id_05e02fe3_fk_sys_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `user_sysuserrole_role_id_24469268_fk_user_sysrole_id` FOREIGN KEY (`role_id`) REFERENCES `sys_role` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `user_sysuserrole_user_id_05e02fe3_fk_sys_user_id` FOREIGN KEY (`user_id`) REFERENCES `sys_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 48 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of sys_user_role
-- ----------------------------
INSERT INTO `sys_user_role` VALUES (27, 1, 19);
INSERT INTO `sys_user_role` VALUES (28, 1, 1);
INSERT INTO `sys_user_role` VALUES (31, 1, 18);
INSERT INTO `sys_user_role` VALUES (32, 2, 3);
INSERT INTO `sys_user_role` VALUES (33, 3, 6);
INSERT INTO `sys_user_role` VALUES (34, 5, 7);
INSERT INTO `sys_user_role` VALUES (35, 4, 7);
INSERT INTO `sys_user_role` VALUES (36, 5, 8);
INSERT INTO `sys_user_role` VALUES (37, 2, 8);
INSERT INTO `sys_user_role` VALUES (38, 6, 11);
INSERT INTO `sys_user_role` VALUES (42, 20, 17);
INSERT INTO `sys_user_role` VALUES (44, 24, 15);
INSERT INTO `sys_user_role` VALUES (45, 1, 21);
INSERT INTO `sys_user_role` VALUES (46, 1, 22);
INSERT INTO `sys_user_role` VALUES (47, 1, 24);

SET FOREIGN_KEY_CHECKS = 1;
