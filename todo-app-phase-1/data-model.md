# Data Model: Evolution of Todo – Mastering Spec-Driven Development & Cloud-Native AI

**Date**: 2026-01-12
**Feature**: Evolution of Todo – Mastering Spec-Driven Development & Cloud-Native AI

## Phase I: In-Memory Python Console Application

### Task Entity
The Task entity represents a single item in the todo list with the following properties:

- **id** (string): A unique identifier for the task in format "TASK-{sequential_number}"
- **description** (string): The text description of the task (non-empty, 1-500 characters)
- **status** (enum): The completion status of the task (Complete/Incomplete)
- **priority** (enum): The priority level of the task (High/Medium/Low)
- **tags** (list of strings): User-defined categories for the task (up to 5 tags, 1-50 chars each)
- **due_date** (date): The date by which the task should be completed (optional, YYYY-MM-DD format)
- **created_date** (date): The date the task was created
- **completed_date** (date): The date the task was marked complete (optional)
- **recurrence_pattern** (enum): The recurrence pattern for recurring tasks (None/Daily/Weekly/Monthly)
- **next_occurrence** (date): The date of the next occurrence for recurring tasks (optional)

### Business Rules
- **BR-001**: A task's status can only be "Complete" or "Incomplete"
- **BR-002**: A task's priority can only be "High", "Medium", or "Low"
- **BR-003**: A task's description cannot be empty or contain only whitespace
- **BR-004**: A task's due date must be a valid date in the future (for non-recurring tasks)
- **BR-005**: When a recurring task is marked complete, the system creates the next occurrence based on the recurrence pattern
- **BR-006**: A task cannot have a completed date if its status is "Incomplete"
- **BR-007**: A recurring task with pattern "None" cannot have a next_occurrence value

### TaskList Entity
- **tasks** (list of Task objects): Collection of all tasks in the system
- **next_id** (integer): Counter for generating unique task IDs

## Phase II: Web Application with Persistence

### Task Entity (Enhanced)
Building on Phase I with additional fields for web application:

- **id** (integer): Primary key in database
- **external_id** (string): Unique identifier in format "TASK-{sequential_number}"
- **description** (string): The text description of the task (non-empty, 1-500 characters)
- **status** (enum): The completion status of the task (Complete/Incomplete)
- **priority** (enum): The priority level of the task (High/Medium/Low)
- **tags** (JSONB): User-defined categories for the task (up to 5 tags)
- **due_date** (date): The date by which the task should be completed (optional)
- **created_date** (timestamp): The timestamp when the task was created
- **completed_date** (timestamp): The timestamp when the task was marked complete (optional)
- **recurrence_pattern** (enum): The recurrence pattern for recurring tasks (None/Daily/Weekly/Monthly)
- **next_occurrence** (date): The date of the next occurrence for recurring tasks (optional)
- **user_id** (integer): Foreign key linking to the user who owns the task

### User Entity
- **id** (integer): Primary key in database
- **username** (string): Unique username (5-50 characters)
- **email** (string): Unique email address (valid format)
- **password_hash** (string): Hashed password
- **created_date** (timestamp): Account creation timestamp
- **last_login** (timestamp): Last login timestamp (optional)

### Session Entity
- **id** (integer): Primary key in database
- **user_id** (integer): Foreign key linking to user
- **session_token** (string): Unique session token
- **expires_at** (timestamp): Session expiration time
- **created_at** (timestamp): Session creation time

## Phase III: Cloud Deployment

### Task Entity (Cloud Optimized)
Building on Phase II with additional fields for cloud deployment:

- **id** (UUID): Globally unique identifier
- **external_id** (string): Unique identifier in format "TASK-{sequential_number}"
- **description** (string): The text description of the task (non-empty, 1-500 characters)
- **status** (enum): The completion status of the task (Complete/Incomplete)
- **priority** (enum): The priority level of the task (High/Medium/Low)
- **tags** (JSONB): User-defined categories for the task (up to 5 tags)
- **due_date** (date): The date by which the task should be completed (optional)
- **created_date** (timestamp): The timestamp when the task was created
- **completed_date** (timestamp): The timestamp when the task was marked complete (optional)
- **recurrence_pattern** (enum): The recurrence pattern for recurring tasks (None/Daily/Weekly/Monthly)
- **next_occurrence** (date): The date of the next occurrence for recurring tasks (optional)
- **user_id** (UUID): Foreign key linking to the user who owns the task
- **version** (integer): For optimistic locking
- **created_by** (UUID): ID of user who created the task
- **updated_by** (UUID): ID of user who last updated the task
- **updated_at** (timestamp): Last update timestamp

### User Entity (Cloud Optimized)
- **id** (UUID): Globally unique identifier
- **username** (string): Unique username (5-50 characters)
- **email** (string): Unique email address (valid format)
- **password_hash** (string): Hashed password
- **email_verified** (boolean): Whether email has been verified
- **profile_image_url** (string): URL to profile image (optional)
- **preferences** (JSONB): User preferences (theme, timezone, etc.)
- **created_date** (timestamp): Account creation timestamp
- **last_login** (timestamp): Last login timestamp (optional)
- **last_activity** (timestamp): Last activity timestamp
- **is_active** (boolean): Whether account is active

## Phase IV: AI Integration

### Task Entity (AI-Enhanced)
Building on Phase III with additional fields for AI integration:

- **id** (UUID): Globally unique identifier
- **external_id** (string): Unique identifier in format "TASK-{sequential_number}"
- **description** (string): The text description of the task (non-empty, 1-500 characters)
- **status** (enum): The completion status of the task (Complete/Incomplete)
- **priority** (enum): The priority level of the task (High/Medium/Low)
- **ai_suggested_priority** (enum): AI-generated priority level (High/Medium/Low)
- **ai_confidence_score** (float): Confidence score for AI suggestions (0.0-1.0)
- **tags** (JSONB): User-defined categories for the task (up to 5 tags)
- **ai_suggested_tags** (JSONB): AI-generated tags for the task
- **due_date** (date): The date by which the task should be completed (optional)
- **ai_suggested_due_date** (date): AI-generated due date (optional)
- **created_date** (timestamp): The timestamp when the task was created
- **completed_date** (timestamp): The timestamp when the task was marked complete (optional)
- **recurrence_pattern** (enum): The recurrence pattern for recurring tasks (None/Daily/Weekly/Monthly)
- **next_occurrence** (date): The date of the next occurrence for recurring tasks (optional)
- **user_id** (UUID): Foreign key linking to the user who owns the task
- **version** (integer): For optimistic locking
- **created_by** (UUID): ID of user who created the task
- **updated_by** (UUID): ID of user who last updated the task
- **updated_at** (timestamp): Last update timestamp
- **ai_analysis_metadata** (JSONB): Metadata from AI analysis

### AIInteraction Entity
- **id** (UUID): Globally unique identifier
- **user_id** (UUID): Foreign key linking to user
- **interaction_type** (enum): Type of AI interaction (TaskSuggestion/NLProcessing/Analysis)
- **input_text** (text): Original input from user
- **processed_result** (JSONB): Result from AI processing
- **confidence_score** (float): Confidence in AI result (0.0-1.0)
- **created_at** (timestamp): When interaction occurred

## Phase V: Kubernetes Deployment

### Task Entity (Production Ready)
Building on Phase IV with additional fields for production readiness:

- **id** (UUID): Globally unique identifier
- **external_id** (string): Unique identifier in format "TASK-{sequential_number}"
- **description** (string): The text description of the task (non-empty, 1-500 characters)
- **status** (enum): The completion status of the task (Complete/Incomplete)
- **priority** (enum): The priority level of the task (High/Medium/Low)
- **ai_suggested_priority** (enum): AI-generated priority level (High/Medium/Low)
- **ai_confidence_score** (float): Confidence score for AI suggestions (0.0-1.0)
- **tags** (JSONB): User-defined categories for the task (up to 5 tags)
- **ai_suggested_tags** (JSONB): AI-generated tags for the task
- **due_date** (date): The date by which the task should be completed (optional)
- **ai_suggested_due_date** (date): AI-generated due date (optional)
- **created_date** (timestamp): The timestamp when the task was created
- **completed_date** (timestamp): The timestamp when the task was marked complete (optional)
- **recurrence_pattern** (enum): The recurrence pattern for recurring tasks (None/Daily/Weekly/Monthly)
- **next_occurrence** (date): The date of the next occurrence for recurring tasks (optional)
- **user_id** (UUID): Foreign key linking to the user who owns the task
- **version** (integer): For optimistic locking
- **created_by** (UUID): ID of user who created the task
- **updated_by** (UUID): ID of user who last updated the task
- **updated_at** (timestamp): Last update timestamp
- **ai_analysis_metadata** (JSONB): Metadata from AI analysis
- **tenant_id** (UUID): For multi-tenancy support
- **soft_deleted** (boolean): For soft delete functionality
- **deleted_at** (timestamp): When item was soft deleted (optional)

### AuditLog Entity
- **id** (UUID): Globally unique identifier
- **user_id** (UUID): User who performed the action
- **entity_type** (string): Type of entity (Task, User, etc.)
- **entity_id** (UUID): ID of the entity
- **action** (string): Action performed (CREATE, UPDATE, DELETE)
- **old_values** (JSONB): Previous values before change
- **new_values** (JSONB): New values after change
- **timestamp** (timestamp): When action occurred
- **ip_address** (string): IP address of user
- **user_agent** (string): User agent string

### HealthCheck Entity
- **id** (UUID): Globally unique identifier
- **service_name** (string): Name of the service
- **status** (enum): Health status (Healthy/Warning/Error)
- **response_time_ms** (integer): Response time in milliseconds
- **dependencies_status** (JSONB): Status of dependent services
- **timestamp** (timestamp): When check was performed