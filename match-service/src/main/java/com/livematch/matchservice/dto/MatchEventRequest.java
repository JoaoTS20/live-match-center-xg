package com.livematch.matchservice.dto;

import com.livematch.matchservice.entity.EventType;
import jakarta.validation.constraints.*;

// Inbound API payload
public record MatchEventRequest(
        @NotBlank @Size(max = 255) String matchId,
        @NotBlank @Size(max = 255) String team,
        @NotBlank @Size(max = 255) String playerName,
        @NotNull EventType eventType,
        @NotNull @DecimalMin("0.0") @DecimalMax("100.0") Double x,
        @NotNull @DecimalMin("0.0") @DecimalMax("100.0") Double y,
        @NotNull @Min(0) @Max(130) Integer minute
) {}
