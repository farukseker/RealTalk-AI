<template>
    <div class="card bg-base-100 w-full shadow-sm">
        <figure>
            <img
            class="max-h-25 min-h-25 w-full object-cover" :src="scenario.poster_url" :alt="scenario.title"
            />
        </figure>
        <div class="card-body">
            <div class="flex gap-2">
                <div v-if="scenario.completed" class="w-[30px] h-[30px] rounded-full shadow bg-primary justify-center flex">
                    <font-awesome class="my-auto text-base-100" :icon="faCheck" />
                </div>
                <h2 class="card-title">{{ scenario.title }}</h2>
            </div>
            <p>{{ scenario.description }}</p>
            <div class="card-actions justify-end">
            <button class="btn btn-primary" @click="$router.push(`play/${scenario.id}`)">
                Play
            </button>
            </div>
        </div>
    </div>
</template>

<script setup>
import { faCheck } from '@fortawesome/free-solid-svg-icons';
defineProps(['scenario'])
</script>