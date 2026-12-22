import type { CreateTicketRequest } from '../ticket.models.js';

/**
 * Removes accidental leading and trailing whitespace before sending a ticket
 * to the API. Internal whitespace and the email's original casing are kept.
 */
export function normalizeCreateTicketRequest(
  request: CreateTicketRequest
): CreateTicketRequest {
  return {
    title: request.title.trim(),
    description: request.description.trim(),
    requesterEmail: request.requesterEmail.trim(),
    priority: request.priority
  };
}
