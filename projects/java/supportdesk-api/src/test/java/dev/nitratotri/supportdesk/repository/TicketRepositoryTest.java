package dev.nitratotri.supportdesk.repository;

import dev.nitratotri.supportdesk.domain.Ticket;
import dev.nitratotri.supportdesk.domain.TicketPriority;
import dev.nitratotri.supportdesk.domain.TicketStatus;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.orm.jpa.DataJpaTest;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;

import static org.assertj.core.api.Assertions.assertThat;

@DataJpaTest
class TicketRepositoryTest {

    @Autowired
    private TicketRepository repository;

    @BeforeEach
    void cleanDatabase() {
        repository.deleteAll();
    }

    @Test
    void appliesStatusAndPriorityFiltersTogether() {
        repository.save(ticket("Urgent open", TicketPriority.URGENT, TicketStatus.OPEN));
        repository.save(ticket("Low open", TicketPriority.LOW, TicketStatus.OPEN));
        repository.save(ticket("Urgent resolved", TicketPriority.URGENT, TicketStatus.RESOLVED));

        Page<Ticket> result = repository.search(
                TicketStatus.OPEN,
                TicketPriority.URGENT,
                PageRequest.of(0, 10)
        );

        assertThat(result.getTotalElements()).isEqualTo(1);
        assertThat(result.getContent())
                .extracting(Ticket::getTitle)
                .containsExactly("Urgent open");
    }

    @Test
    void supportsUnfilteredSearchAndPagination() {
        repository.save(ticket("First", TicketPriority.LOW, TicketStatus.OPEN));
        repository.save(ticket("Second", TicketPriority.MEDIUM, TicketStatus.IN_PROGRESS));
        repository.save(ticket("Third", TicketPriority.HIGH, TicketStatus.RESOLVED));

        Page<Ticket> firstPage = repository.search(
                null, null,
                PageRequest.of(0, 2, Sort.by(Sort.Direction.DESC, "createdAt"))
        );
        Page<Ticket> secondPage = repository.search(
                null, null,
                PageRequest.of(1, 2, Sort.by(Sort.Direction.DESC, "createdAt"))
        );

        assertThat(firstPage.getTotalElements()).isEqualTo(3);
        assertThat(firstPage.getTotalPages()).isEqualTo(2);
        assertThat(firstPage.getContent()).hasSize(2);
        assertThat(secondPage.getContent()).hasSize(1);
    }

    private Ticket ticket(String title, TicketPriority priority, TicketStatus status) {
        return new Ticket(
                title,
                "Repository test description",
                "repository-test@example.com",
                priority,
                status
        );
    }
}
